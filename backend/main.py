from fastapi import FastAPI, WebSocket, WebSocketDisconnect, Depends, HTTPException, status, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from typing import List, Optional
import json
import asyncio
from passlib.context import CryptContext
from jose import JWTError, jwt
import os
from dotenv import load_dotenv

from database import get_db, init_db, User, AudioLog, AnomalyEvent, AlertHistory
from audio_processor import AudioProcessor
from model import AnomalyDetectorModel
from alerts import AlertSystem

load_dotenv()

# Initialize FastAPI
app = FastAPI(title="Shadow Guardian API", version="1.0.0")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Security
SECRET_KEY = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# Initialize components
audio_processor = AudioProcessor()
anomaly_model = AnomalyDetectorModel()
alert_system = AlertSystem()

# WebSocket connections
active_connections: List[WebSocket] = []

# Initialize database on startup
@app.on_event("startup")
async def startup_event():
    init_db()
    anomaly_model.load_model()
    print("Shadow Guardian API started successfully")

# Authentication functions
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=15)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    user = db.query(User).filter(User.email == email).first()
    if user is None:
        raise credentials_exception
    return user

# WebSocket manager
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: dict):
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except:
                pass

manager = ConnectionManager()

# Routes
@app.get("/")
async def root():
    return {
        "message": "Shadow Guardian API",
        "version": "1.0.0",
        "status": "operational"
    }

@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "model_loaded": anomaly_model.model is not None
    }

@app.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == form_data.username).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@app.post("/register")
async def register(email: str, password: str, full_name: str, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    hashed_password = get_password_hash(password)
    new_user = User(email=email, hashed_password=hashed_password, full_name=full_name)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"message": "User created successfully", "email": email}

@app.post("/analyze")
async def analyze_audio(file: UploadFile = File(...), db: Session = Depends(get_db)):
    """Analyze uploaded audio file"""
    try:
        # Read audio file
        audio_bytes = await file.read()
        
        # Extract features
        features = audio_processor.process_audio_bytes(audio_bytes)
        feature_vector = audio_processor.create_feature_vector(features)
        
        # Predict anomaly
        anomaly_score, is_anomaly = anomaly_model.predict(feature_vector)
        
        # Log to database
        audio_log = AudioLog(
            rms_energy=features["rms_energy"],
            spectral_centroid=features["spectral_centroid"],
            zero_crossing_rate=features["zero_crossing_rate"],
            mfcc_mean=json.dumps(features["mfcc_mean"]),
            anomaly_score=anomaly_score,
            is_anomaly=is_anomaly
        )
        db.add(audio_log)
        
        # If anomaly detected, create event and trigger alerts
        if is_anomaly:
            severity = "HIGH" if anomaly_score > 0.1 else "MEDIUM"
            anomaly_event = AnomalyEvent(
                anomaly_score=anomaly_score,
                severity=severity,
                description=f"Dangerous silence detected with score {anomaly_score:.4f}"
            )
            db.add(anomaly_event)
            db.commit()
            db.refresh(anomaly_event)
            
            # Trigger alerts
            alert_results = await alert_system.trigger_emergency_alert({
                "anomaly_score": anomaly_score,
                "severity": severity,
                "description": anomaly_event.description
            })
            
            # Log alerts
            for alert_type, result in alert_results.items():
                if result:
                    alert_history = AlertHistory(
                        anomaly_event_id=anomaly_event.id,
                        alert_type=alert_type,
                        recipient=result.get("message", ""),
                        status=result.get("status", "unknown"),
                        error_message=result.get("message") if result.get("status") == "error" else None
                    )
                    db.add(alert_history)
            
            # Broadcast to WebSocket clients
            await manager.broadcast({
                "type": "anomaly",
                "data": {
                    "timestamp": datetime.utcnow().isoformat(),
                    "anomaly_score": anomaly_score,
                    "severity": severity,
                    "is_anomaly": is_anomaly
                }
            })
        
        db.commit()
        
        return {
            "anomaly_score": anomaly_score,
            "is_anomaly": is_anomaly,
            "features": features,
            "timestamp": datetime.utcnow().isoformat()
        }
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/anomalies")
async def get_anomalies(limit: int = 50, db: Session = Depends(get_db)):
    """Get recent anomaly events"""
    anomalies = db.query(AnomalyEvent).order_by(AnomalyEvent.timestamp.desc()).limit(limit).all()
    return [
        {
            "id": a.id,
            "timestamp": a.timestamp.isoformat(),
            "anomaly_score": a.anomaly_score,
            "severity": a.severity,
            "description": a.description,
            "resolved": a.resolved
        }
        for a in anomalies
    ]

@app.get("/audio-logs")
async def get_audio_logs(limit: int = 100, db: Session = Depends(get_db)):
    """Get recent audio logs"""
    logs = db.query(AudioLog).order_by(AudioLog.timestamp.desc()).limit(limit).all()
    return [
        {
            "id": log.id,
            "timestamp": log.timestamp.isoformat(),
            "rms_energy": log.rms_energy,
            "anomaly_score": log.anomaly_score,
            "is_anomaly": log.is_anomaly
        }
        for log in logs
    ]

@app.get("/stats")
async def get_stats(db: Session = Depends(get_db)):
    """Get system statistics"""
    total_logs = db.query(AudioLog).count()
    total_anomalies = db.query(AnomalyEvent).count()
    unresolved_anomalies = db.query(AnomalyEvent).filter(AnomalyEvent.resolved == False).count()
    
    return {
        "total_audio_logs": total_logs,
        "total_anomalies": total_anomalies,
        "unresolved_anomalies": unresolved_anomalies,
        "system_status": "operational"
    }

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            data = await websocket.receive_text()
            # Echo back for testing
            await websocket.send_json({"message": "Connected to Shadow Guardian"})
    except WebSocketDisconnect:
        manager.disconnect(websocket)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)

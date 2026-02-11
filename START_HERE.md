# 🚀 START HERE - Quick Start Guide

## Option 1: Automated Setup (Recommended - 5 minutes)

### Windows:
```cmd
cd shadow-guardian
quickstart.bat
```

### Linux/Mac:
```bash
cd shadow-guardian
chmod +x quickstart.sh
./quickstart.sh
```

This will:
- ✅ Check Python and Node.js
- ✅ Install all dependencies
- ✅ Initialize database
- ✅ Generate demo data
- ✅ Train the AI model

---

## Option 2: Manual Setup (15 minutes)

### Step 1: Setup Backend

```bash
# Navigate to backend
cd shadow-guardian/backend

# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Setup environment
cd ..
copy .env.template .env
# Edit .env if needed (optional for local testing)

# Initialize database
cd backend
python -c "from database import init_db; init_db()"

# Generate demo data
cd ../demo_data
python generate_demo_audio.py

# Train model
cd ../backend
python train.py
```

### Step 2: Run Backend

```bash
# Make sure you're in backend/ with venv activated
uvicorn main:app --reload
```

✅ Backend running at: http://localhost:8000

### Step 3: Setup Frontend (New Terminal)

```bash
# Navigate to frontend
cd shadow-guardian/frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

✅ Frontend running at: http://localhost:3000

### Step 4: Run Demo (New Terminal)

```bash
cd shadow-guardian
python demo_simulation.py
```

---

## Option 3: Docker (Easiest - 2 minutes)

### Prerequisites:
- Docker Desktop installed

### Run:
```bash
cd shadow-guardian/docker
docker-compose up -d
```

Wait 2-3 minutes for services to start, then:

```bash
# Generate demo data
docker-compose exec backend python ../demo_data/generate_demo_audio.py

# Train model
docker-compose exec backend python train.py
```

✅ Access:
- Frontend: http://localhost:3000
- Backend: http://localhost:8000

---

## 🎯 What to Do After Setup

### 1. Open the Dashboard
Go to: http://localhost:3000

### 2. Run the Demo
```bash
python demo_simulation.py
```

This will:
- Analyze normal ambient sounds
- Detect silence anomalies
- Trigger alerts
- Show real-time results

### 3. Try the Dashboard Features
- Upload audio files
- View real-time monitoring
- Check anomaly history
- See alert notifications

---

## 🔍 Verify Everything Works

### Check Backend Health
```bash
curl http://localhost:8000/health
```

Should return:
```json
{
  "status": "healthy",
  "timestamp": "...",
  "model_loaded": true
}
```

### Check Frontend
Open browser: http://localhost:3000
You should see the Shadow Guardian landing page.

### Run Installation Verification
```bash
python verify_installation.py
```

---

## 📁 Project Structure

```
shadow-guardian/
├── backend/          # Python FastAPI backend
├── frontend/         # React frontend
├── demo_data/        # Demo audio files
├── docker/           # Docker configuration
└── START_HERE.md     # This file
```

---

## 🐛 Troubleshooting

### "Python not found"
Install Python 3.10+ from: https://www.python.org/downloads/

### "Node not found"
Install Node.js 18+ from: https://nodejs.org/

### "Port 8000 already in use"
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:8000 | xargs kill -9
```

### "Module not found"
```bash
# Reinstall dependencies
cd backend
pip install -r requirements.txt
```

### "npm install fails"
```bash
cd frontend
npm cache clean --force
rm -rf node_modules package-lock.json
npm install
```

---

## 📞 Need Help?

1. Check **SETUP.md** for detailed instructions
2. Check **QUICK_COMMANDS.md** for command reference
3. Run `python verify_installation.py` to diagnose issues

---

## 🎉 You're Ready!

Once everything is running:
1. ✅ Backend at http://localhost:8000
2. ✅ Frontend at http://localhost:3000
3. ✅ Run `python demo_simulation.py`
4. ✅ Explore the dashboard!

**Enjoy Shadow Guardian!** 🛡️

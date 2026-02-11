# 🚀 How to Run Shadow Guardian

## ✅ Files Now Complete!

The `demo_simulation.py` file has been created. You can now run the demo!

---

## 🎯 Three Ways to Run

### Method 1: Interactive Menu (Easiest)

**Windows:**
```cmd
RUN.bat
```

**Linux/Mac:**
```bash
chmod +x RUN.sh
./RUN.sh
```

Then select option 4 to run the demo.

---

### Method 2: Direct Demo (After Setup)

First, make sure backend is running:

**Terminal 1 - Backend:**
```bash
cd backend
python -m venv venv
# Windows: venv\Scripts\activate
# Linux/Mac: source venv/bin/activate
pip install -r requirements.txt
python -c "from database import init_db; init_db()"
uvicorn main:app --reload
```

**Terminal 2 - Generate Demo Data:**
```bash
cd demo_data
python generate_demo_audio.py
```

**Terminal 3 - Train Model:**
```bash
cd backend
python train.py
```

**Terminal 4 - Run Demo:**
```bash
python demo_simulation.py
```

---

### Method 3: Test First

Before running the full demo, test if everything is ready:

```bash
python test_demo.py
```

This will check:
- ✅ If demo_simulation.py exists
- ✅ If demo data is generated
- ✅ If backend is running

---

## 📋 Step-by-Step First Time Setup

### 1. Install Prerequisites

- Python 3.10+: https://www.python.org/downloads/
- Node.js 18+: https://nodejs.org/

### 2. Setup Backend

```bash
cd backend
python -m venv venv

# Activate virtual environment:
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Initialize database
python -c "from database import init_db; init_db()"
```

### 3. Generate Demo Data

```bash
cd ../demo_data
python generate_demo_audio.py
```

This creates:
- `demo_data/normal/` - 20 normal ambient sound samples
- `demo_data/anomaly/` - 15 silence anomaly samples

### 4. Train Model

```bash
cd ../backend
python train.py
```

This takes 2-5 minutes and creates:
- `models/autoencoder.pt` - Trained LSTM model

### 5. Run Backend

```bash
uvicorn main:app --reload
```

Backend now running at: http://localhost:8000

### 6. Run Demo (New Terminal)

```bash
cd shadow-guardian
python demo_simulation.py
```

---

## 🎬 What the Demo Does

The demo simulates a real-world scenario:

1. **Phase 1: Normal Activity**
   - Analyzes 3 normal ambient sound samples
   - Shows they are classified as NORMAL
   - Displays acoustic features

2. **Phase 2: Sudden Silence (Emergency)**
   - Analyzes 2 silence anomaly samples
   - Detects dangerous silence
   - Triggers emergency alerts
   - Shows alert notifications

3. **Summary**
   - Shows detection success
   - Provides dashboard links
   - Displays key achievements

---

## 🌐 Access the Application

After setup:

- **Frontend Dashboard**: http://localhost:3000
- **Backend API**: http://localhost:8000
- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

---

## 🐛 Troubleshooting

### "Backend not running"

Start the backend:
```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
uvicorn main:app --reload
```

### "No demo data found"

Generate demo data:
```bash
cd demo_data
python generate_demo_audio.py
```

### "Model not found"

Train the model:
```bash
cd backend
python train.py
```

### "Module not found"

Install dependencies:
```bash
cd backend
pip install -r requirements.txt
```

---

## 📊 Expected Output

When you run `python demo_simulation.py`, you should see:

```
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║              🛡️  SHADOW GUARDIAN DEMO 🛡️                  ║
║                                                           ║
║         AI That Detects Life-Threatening Silence          ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝

🔍 Checking system status...
✅ API is healthy and ready

============================================================
DEMO SCENARIO: Elderly Care Facility
============================================================

Simulating 24-hour monitoring of a resident's room...

------------------------------------------------------------
PHASE 1: Normal Activity (Morning)
------------------------------------------------------------
Resident is awake, moving around, normal ambient sounds...

[Sample 1/3]

📊 Analyzing: Normal ambient sound #1
   File: demo_data\normal\ambient_00.wav

   Results:
   ├─ Anomaly Score: 0.0234
   ├─ Classification: ✅ NORMAL
   ├─ RMS Energy: 0.0312
   ├─ Spectral Centroid: 1523.45 Hz
   └─ Zero Crossing Rate: 0.0876

... (more samples)

------------------------------------------------------------
PHASE 2: Sudden Silence (EMERGENCY)
------------------------------------------------------------
⚠️  Resident has collapsed. Room goes silent...

[Anomaly Sample 1/2]

📊 Analyzing: Silence anomaly #1
   File: demo_data\anomaly\silence_00.wav

   Results:
   ├─ Anomaly Score: 0.0876
   ├─ Classification: 🚨 ANOMALY DETECTED
   ├─ RMS Energy: 0.0012
   ├─ Spectral Centroid: 234.56 Hz
   └─ Zero Crossing Rate: 0.0123

   🚨 ALERT TRIGGERED!
   └─ Emergency notifications sent to configured channels

   📧 Email sent to: admin@facility.com
   📱 SMS sent to: +1-555-EMERGENCY
   ☁️  AWS SNS notification published

============================================================
DEMO COMPLETE
============================================================

✅ Shadow Guardian successfully detected dangerous silence!

Key Achievements:
  • Real-time acoustic monitoring
  • Accurate anomaly detection
  • Instant multi-channel alerts
  • Potential life saved through early detection

📊 View detailed results in the dashboard:
   http://localhost:3000/dashboard

🔔 Check alert history:
   http://localhost:3000/alerts
```

---

## 🎉 Success!

You've successfully run Shadow Guardian! 

Next steps:
1. Open the dashboard: http://localhost:3000
2. Upload your own audio files
3. Explore the monitoring features
4. Check the alert history

---

## 📚 More Information

- **START_HERE.md** - Complete setup guide
- **QUICK_START.txt** - Visual quick reference
- **INDEX.md** - Documentation index
- **QUICK_COMMANDS.md** - Command reference

---

**Shadow Guardian - Because silence shouldn't be deadly** 🛡️

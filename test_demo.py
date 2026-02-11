#!/usr/bin/env python3
"""
Quick test to verify demo can run
"""
import os
from pathlib import Path

print("🔍 Checking demo requirements...")
print()

# Check if demo_simulation.py exists
if Path("demo_simulation.py").exists():
    print("✅ demo_simulation.py found")
else:
    print("❌ demo_simulation.py not found")

# Check if demo_data directory exists
if Path("demo_data").exists():
    print("✅ demo_data directory found")
    
    # Check for audio files
    normal_files = list(Path("demo_data/normal").glob("*.wav"))
    anomaly_files = list(Path("demo_data/anomaly").glob("*.wav"))
    
    if normal_files:
        print(f"✅ Found {len(normal_files)} normal audio samples")
    else:
        print("⚠️  No normal audio samples found")
        print("   Run: cd demo_data && python generate_demo_audio.py")
    
    if anomaly_files:
        print(f"✅ Found {len(anomaly_files)} anomaly audio samples")
    else:
        print("⚠️  No anomaly audio samples found")
        print("   Run: cd demo_data && python generate_demo_audio.py")
else:
    print("❌ demo_data directory not found")

# Check if backend is accessible
print()
print("📡 Checking backend...")
try:
    import requests
    response = requests.get("http://localhost:8000/health", timeout=2)
    if response.status_code == 200:
        print("✅ Backend is running and healthy")
    else:
        print(f"⚠️  Backend returned status {response.status_code}")
except requests.exceptions.ConnectionError:
    print("⚠️  Backend not running")
    print("   Start it with: cd backend && uvicorn main:app --reload")
except ImportError:
    print("⚠️  requests library not installed")
    print("   Install with: pip install requests")
except Exception as e:
    print(f"⚠️  Error: {e}")

print()
print("="*60)
print("To run the demo:")
print("  python demo_simulation.py")
print("="*60)

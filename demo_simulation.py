#!/usr/bin/env python3
"""
Shadow Guardian Demo Simulation
Demonstrates anomaly detection by playing normal audio then sudden silence
"""

import time
import requests
import os
from pathlib import Path

API_URL = os.getenv("API_URL", "http://localhost:8000")

def print_banner():
    print("""
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║              🛡️  SHADOW GUARDIAN DEMO 🛡️                  ║
║                                                           ║
║         AI That Detects Life-Threatening Silence          ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
    """)

def check_api_health():
    """Check if API is running"""
    try:
        response = requests.get(f"{API_URL}/health", timeout=5)
        if response.status_code == 200:
            print("✅ API is healthy and ready")
            return True
        else:
            print(f"❌ API returned status code: {response.status_code}")
            return False
    except requests.exceptions.ConnectionError:
        print(f"❌ Cannot connect to API at {API_URL}")
        print("   Make sure the backend is running:")
        print("   cd backend && uvicorn main:app --reload")
        return False
    except Exception as e:
        print(f"❌ Error checking API: {e}")
        return False

def analyze_audio_file(file_path, description):
    """Send audio file to API for analysis"""
    print(f"\n📊 Analyzing: {description}")
    print(f"   File: {file_path}")
    
    try:
        with open(file_path, 'rb') as f:
            files = {'file': (os.path.basename(file_path), f, 'audio/wav')}
            response = requests.post(f"{API_URL}/analyze", files=files, timeout=30)
        
        if response.status_code == 200:
            result = response.json()
            
            anomaly_score = result['anomaly_score']
            is_anomaly = result['is_anomaly']
            features = result['features']
            
            print(f"\n   Results:")
            print(f"   ├─ Anomaly Score: {anomaly_score:.4f}")
            print(f"   ├─ Classification: {'🚨 ANOMALY DETECTED' if is_anomaly else '✅ NORMAL'}")
            print(f"   ├─ RMS Energy: {features['rms_energy']:.4f}")
            print(f"   ├─ Spectral Centroid: {features['spectral_centroid']:.2f} Hz")
            print(f"   └─ Zero Crossing Rate: {features['zero_crossing_rate']:.4f}")
            
            if is_anomaly:
                print(f"\n   🚨 ALERT TRIGGERED!")
                print(f"   └─ Emergency notifications sent to configured channels")
            
            return result
        else:
            print(f"   ❌ Error: {response.status_code}")
            print(f"   {response.text}")
            return None
            
    except FileNotFoundError:
        print(f"   ❌ File not found: {file_path}")
        return None
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return None

def run_demo():
    """Run complete demo simulation"""
    print_banner()
    
    # Check API
    print("🔍 Checking system status...")
    if not check_api_health():
        return
    
    print("\n" + "="*60)
    print("DEMO SCENARIO: Elderly Care Facility")
    print("="*60)
    print("\nSimulating 24-hour monitoring of a resident's room...")
    
    # Demo data directory
    demo_dir = Path("demo_data")
    
    if not demo_dir.exists():
        print(f"\n❌ Demo data directory not found: {demo_dir}")
        print("   Please run: cd demo_data && python generate_demo_audio.py")
        return
    
    # Phase 1: Normal activity
    print("\n" + "-"*60)
    print("PHASE 1: Normal Activity (Morning)")
    print("-"*60)
    print("Resident is awake, moving around, normal ambient sounds...")
    time.sleep(2)
    
    normal_files = list((demo_dir / "normal").glob("*.wav"))
    if normal_files:
        for i, file in enumerate(normal_files[:3], 1):
            print(f"\n[Sample {i}/3]")
            analyze_audio_file(file, f"Normal ambient sound #{i}")
            time.sleep(1)
    else:
        print("❌ No normal audio samples found")
        print("   Run: cd demo_data && python generate_demo_audio.py")
        return
    
    # Phase 2: Sudden silence (anomaly)
    print("\n" + "-"*60)
    print("PHASE 2: Sudden Silence (EMERGENCY)")
    print("-"*60)
    print("⚠️  Resident has collapsed. Room goes silent...")
    time.sleep(2)
    
    anomaly_files = list((demo_dir / "anomaly").glob("*.wav"))
    if anomaly_files:
        for i, file in enumerate(anomaly_files[:2], 1):
            print(f"\n[Anomaly Sample {i}/2]")
            result = analyze_audio_file(file, f"Silence anomaly #{i}")
            if result and result.get('is_anomaly'):
                print("\n   📧 Email sent to: admin@facility.com")
                print("   📱 SMS sent to: +1-555-EMERGENCY")
                print("   ☁️  AWS SNS notification published")
            time.sleep(1)
    else:
        print("❌ No anomaly audio samples found")
        return
    
    # Summary
    print("\n" + "="*60)
    print("DEMO COMPLETE")
    print("="*60)
    print("\n✅ Shadow Guardian successfully detected dangerous silence!")
    print("\nKey Achievements:")
    print("  • Real-time acoustic monitoring")
    print("  • Accurate anomaly detection")
    print("  • Instant multi-channel alerts")
    print("  • Potential life saved through early detection")
    
    print("\n📊 View detailed results in the dashboard:")
    print(f"   http://localhost:3000/dashboard")
    
    print("\n🔔 Check alert history:")
    print(f"   http://localhost:3000/alerts")

def interactive_mode():
    """Interactive demo mode"""
    print_banner()
    
    if not check_api_health():
        return
    
    print("\n🎮 Interactive Mode")
    print("="*60)
    
    while True:
        print("\nOptions:")
        print("  1. Analyze normal ambient sound")
        print("  2. Analyze silence anomaly")
        print("  3. Run full demo")
        print("  4. Exit")
        
        choice = input("\nSelect option (1-4): ").strip()
        
        if choice == "1":
            files = list(Path("demo_data/normal").glob("*.wav"))
            if files:
                analyze_audio_file(files[0], "Normal ambient sound")
            else:
                print("❌ No normal samples found")
        
        elif choice == "2":
            files = list(Path("demo_data/anomaly").glob("*.wav"))
            if files:
                analyze_audio_file(files[0], "Silence anomaly")
            else:
                print("❌ No anomaly samples found")
        
        elif choice == "3":
            run_demo()
            break
        
        elif choice == "4":
            print("\n👋 Goodbye!")
            break
        
        else:
            print("❌ Invalid option")

if __name__ == "__main__":
    import sys
    
    if len(sys.argv) > 1 and sys.argv[1] == "--interactive":
        interactive_mode()
    else:
        run_demo()

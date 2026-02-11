"""
API Testing Script for Shadow Guardian
"""
import requests
import json
from pathlib import Path

API_URL = "http://localhost:8000"

def test_health():
    """Test health endpoint"""
    print("Testing /health endpoint...")
    response = requests.get(f"{API_URL}/health")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print()

def test_stats():
    """Test stats endpoint"""
    print("Testing /stats endpoint...")
    response = requests.get(f"{API_URL}/stats")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), indent=2)}")
    print()

def test_analyze_audio():
    """Test audio analysis endpoint"""
    print("Testing /analyze endpoint...")
    
    # Find a demo audio file
    demo_files = list(Path("../demo_data/normal").glob("*.wav"))
    if not demo_files:
        print("No demo audio files found. Run generate_demo_audio.py first.")
        return
    
    audio_file = demo_files[0]
    print(f"Using file: {audio_file}")
    
    with open(audio_file, 'rb') as f:
        files = {'file': (audio_file.name, f, 'audio/wav')}
        response = requests.post(f"{API_URL}/analyze", files=files)
    
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        result = response.json()
        print(f"Anomaly Score: {result['anomaly_score']:.4f}")
        print(f"Is Anomaly: {result['is_anomaly']}")
        print(f"Features: {json.dumps(result['features'], indent=2)}")
    else:
        print(f"Error: {response.text}")
    print()

def test_get_anomalies():
    """Test get anomalies endpoint"""
    print("Testing /anomalies endpoint...")
    response = requests.get(f"{API_URL}/anomalies?limit=5")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        anomalies = response.json()
        print(f"Found {len(anomalies)} anomalies")
        for anomaly in anomalies[:3]:
            print(f"  - ID: {anomaly['id']}, Score: {anomaly['anomaly_score']:.4f}, Severity: {anomaly['severity']}")
    print()

def test_get_audio_logs():
    """Test get audio logs endpoint"""
    print("Testing /audio-logs endpoint...")
    response = requests.get(f"{API_URL}/audio-logs?limit=5")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        logs = response.json()
        print(f"Found {len(logs)} audio logs")
        for log in logs[:3]:
            print(f"  - ID: {log['id']}, Score: {log['anomaly_score']:.4f}, Anomaly: {log['is_anomaly']}")
    print()

def run_all_tests():
    """Run all API tests"""
    print("="*60)
    print("Shadow Guardian API Tests")
    print("="*60)
    print()
    
    try:
        test_health()
        test_stats()
        test_analyze_audio()
        test_get_anomalies()
        test_get_audio_logs()
        
        print("="*60)
        print("All tests completed!")
        print("="*60)
    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to API. Make sure the backend is running:")
        print("   cd backend && uvicorn main:app --reload")
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    run_all_tests()

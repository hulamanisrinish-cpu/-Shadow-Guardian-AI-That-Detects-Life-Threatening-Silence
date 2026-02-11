#!/usr/bin/env python3
"""
Shadow Guardian Installation Verification Script
Checks if all components are properly installed and configured
"""

import sys
import subprocess
import os
from pathlib import Path

def print_header(text):
    print("\n" + "="*60)
    print(f"  {text}")
    print("="*60)

def check_python():
    """Check Python version"""
    print("\n🐍 Checking Python...")
    version = sys.version_info
    if version.major >= 3 and version.minor >= 10:
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} (OK)")
        return True
    else:
        print(f"❌ Python {version.major}.{version.minor}.{version.micro} (Need 3.10+)")
        return False

def check_node():
    """Check Node.js version"""
    print("\n📦 Checking Node.js...")
    try:
        result = subprocess.run(['node', '--version'], capture_output=True, text=True)
        version = result.stdout.strip()
        print(f"✅ Node.js {version} (OK)")
        return True
    except FileNotFoundError:
        print("❌ Node.js not found")
        return False

def check_docker():
    """Check Docker"""
    print("\n🐳 Checking Docker...")
    try:
        result = subprocess.run(['docker', '--version'], capture_output=True, text=True)
        version = result.stdout.strip()
        print(f"✅ {version} (OK)")
        return True
    except FileNotFoundError:
        print("⚠️  Docker not found (optional)")
        return False

def check_files():
    """Check if all required files exist"""
    print("\n📁 Checking project files...")
    
    required_files = [
        "backend/main.py",
        "backend/model.py",
        "backend/train.py",
        "backend/audio_processor.py",
        "backend/requirements.txt",
        "frontend/package.json",
        "frontend/src/App.jsx",
        "docker/Dockerfile",
        "docker/docker-compose.yml",
        "README.md",
        "SETUP.md"
    ]
    
    all_exist = True
    for file in required_files:
        if Path(file).exists():
            print(f"✅ {file}")
        else:
            print(f"❌ {file} (missing)")
            all_exist = False
    
    return all_exist

def check_backend_deps():
    """Check if backend dependencies are installed"""
    print("\n🔧 Checking backend dependencies...")
    
    required_packages = [
        'fastapi',
        'uvicorn',
        'torch',
        'librosa',
        'sqlalchemy',
        'numpy'
    ]
    
    all_installed = True
    for package in required_packages:
        try:
            __import__(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} (not installed)")
            all_installed = False
    
    return all_installed

def check_env_file():
    """Check if .env file exists"""
    print("\n⚙️  Checking configuration...")
    
    if Path(".env").exists():
        print("✅ .env file exists")
        return True
    elif Path(".env.template").exists():
        print("⚠️  .env file not found (template exists)")
        print("   Run: cp .env.template .env")
        return False
    else:
        print("❌ No .env or .env.template found")
        return False

def check_database():
    """Check if database is initialized"""
    print("\n💾 Checking database...")
    
    if Path("backend/shadow_guardian.db").exists():
        print("✅ Database file exists")
        return True
    else:
        print("⚠️  Database not initialized")
        print("   Run: cd backend && python -c 'from database import init_db; init_db()'")
        return False

def check_model():
    """Check if model is trained"""
    print("\n🧠 Checking AI model...")
    
    if Path("backend/models/autoencoder.pt").exists():
        print("✅ Model file exists")
        return True
    else:
        print("⚠️  Model not trained")
        print("   Run: cd backend && python train.py")
        return False

def check_demo_data():
    """Check if demo data exists"""
    print("\n🎵 Checking demo data...")
    
    normal_files = list(Path("demo_data/normal").glob("*.wav"))
    anomaly_files = list(Path("demo_data/anomaly").glob("*.wav"))
    
    if normal_files and anomaly_files:
        print(f"✅ Demo data exists ({len(normal_files)} normal, {len(anomaly_files)} anomaly)")
        return True
    else:
        print("⚠️  Demo data not generated")
        print("   Run: cd demo_data && python generate_demo_audio.py")
        return False

def print_summary(checks):
    """Print summary of checks"""
    print_header("VERIFICATION SUMMARY")
    
    passed = sum(checks.values())
    total = len(checks)
    
    print(f"\nPassed: {passed}/{total}")
    print()
    
    for check, result in checks.items():
        status = "✅" if result else "❌"
        print(f"{status} {check}")
    
    if passed == total:
        print("\n🎉 All checks passed! Shadow Guardian is ready to run.")
        print("\nNext steps:")
        print("  1. Start backend: cd backend && uvicorn main:app --reload")
        print("  2. Start frontend: cd frontend && npm run dev")
        print("  3. Run demo: python demo_simulation.py")
    else:
        print("\n⚠️  Some checks failed. Please fix the issues above.")
        print("\nFor detailed setup instructions, see SETUP.md")

def main():
    print("""
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║         🛡️  SHADOW GUARDIAN VERIFICATION 🛡️                ║
║                                                           ║
║              Installation Verification Tool               ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
    """)
    
    checks = {
        "Python 3.10+": check_python(),
        "Node.js": check_node(),
        "Docker (optional)": check_docker(),
        "Project files": check_files(),
        "Backend dependencies": check_backend_deps(),
        "Configuration (.env)": check_env_file(),
        "Database": check_database(),
        "AI Model": check_model(),
        "Demo data": check_demo_data()
    }
    
    print_summary(checks)

if __name__ == "__main__":
    main()

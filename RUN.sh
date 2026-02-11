#!/bin/bash

echo "╔═══════════════════════════════════════════════════════════╗"
echo "║                                                           ║"
echo "║              🛡️  SHADOW GUARDIAN RUNNER 🛡️                 ║"
echo "║                                                           ║"
echo "╚═══════════════════════════════════════════════════════════╝"
echo ""

echo "Choose how to run Shadow Guardian:"
echo ""
echo "1. Quick Setup (First time - installs everything)"
echo "2. Run Backend Only"
echo "3. Run Frontend Only"
echo "4. Run Demo Simulation"
echo "5. Run with Docker"
echo "6. Exit"
echo ""

read -p "Enter your choice (1-6): " choice

case $choice in
    1)
        echo ""
        echo "Running quick setup..."
        chmod +x quickstart.sh
        ./quickstart.sh
        ;;
    2)
        echo ""
        echo "Starting backend..."
        cd backend
        if [ ! -d "venv" ]; then
            echo "Creating virtual environment..."
            python3 -m venv venv
        fi
        source venv/bin/activate
        echo "Installing dependencies..."
        pip install -r requirements.txt -q
        echo "Starting FastAPI server..."
        uvicorn main:app --reload
        ;;
    3)
        echo ""
        echo "Starting frontend..."
        cd frontend
        if [ ! -d "node_modules" ]; then
            echo "Installing dependencies..."
            npm install
        fi
        echo "Starting development server..."
        npm run dev
        ;;
    4)
        echo ""
        echo "Running demo simulation..."
        python3 demo_simulation.py
        ;;
    5)
        echo ""
        echo "Starting with Docker..."
        cd docker
        docker-compose up -d
        echo ""
        echo "Services starting..."
        echo "Backend: http://localhost:8000"
        echo "Frontend: http://localhost:3000"
        echo ""
        echo "Run these commands to complete setup:"
        echo "  docker-compose exec backend python ../demo_data/generate_demo_audio.py"
        echo "  docker-compose exec backend python train.py"
        ;;
    6)
        echo ""
        echo "Goodbye!"
        exit 0
        ;;
    *)
        echo "Invalid choice"
        ;;
esac

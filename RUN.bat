@echo off
echo ╔═══════════════════════════════════════════════════════════╗
echo ║                                                           ║
echo ║              🛡️  SHADOW GUARDIAN RUNNER 🛡️                 ║
echo ║                                                           ║
echo ╚═══════════════════════════════════════════════════════════╝
echo.

echo Choose how to run Shadow Guardian:
echo.
echo 1. Quick Setup (First time - installs everything)
echo 2. Run Backend Only
echo 3. Run Frontend Only
echo 4. Run Demo Simulation
echo 5. Run with Docker
echo 6. Exit
echo.

set /p choice="Enter your choice (1-6): "

if "%choice%"=="1" goto setup
if "%choice%"=="2" goto backend
if "%choice%"=="3" goto frontend
if "%choice%"=="4" goto demo
if "%choice%"=="5" goto docker
if "%choice%"=="6" goto end

:setup
echo.
echo Running quick setup...
call quickstart.bat
goto end

:backend
echo.
echo Starting backend...
cd backend
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)
call venv\Scripts\activate
echo Installing dependencies...
pip install -r requirements.txt -q
echo Starting FastAPI server...
uvicorn main:app --reload
goto end

:frontend
echo.
echo Starting frontend...
cd frontend
if not exist node_modules (
    echo Installing dependencies...
    npm install
)
echo Starting development server...
npm run dev
goto end

:demo
echo.
echo Running demo simulation...
python demo_simulation.py
pause
goto end

:docker
echo.
echo Starting with Docker...
cd docker
docker-compose up -d
echo.
echo Services starting...
echo Backend: http://localhost:8000
echo Frontend: http://localhost:3000
echo.
echo Run these commands to complete setup:
echo   docker-compose exec backend python ../demo_data/generate_demo_audio.py
echo   docker-compose exec backend python train.py
pause
goto end

:end
echo.
echo Goodbye!

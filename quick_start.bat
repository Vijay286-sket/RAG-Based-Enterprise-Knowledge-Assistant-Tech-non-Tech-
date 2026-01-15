@echo off
echo ========================================
echo Enterprise Knowledge Assistant Setup
echo ========================================
echo.

echo Step 1: Checking Python...
python --version
if %errorlevel% neq 0 (
    echo ERROR: Python not found. Please install Python 3.9+
    pause
    exit /b 1
)
echo.

echo Step 2: Checking Node.js...
node --version
if %errorlevel% neq 0 (
    echo ERROR: Node.js not found. Please install Node.js 16+
    pause
    exit /b 1
)
echo.

echo Step 3: Setting up backend...
cd backend
if not exist .env (
    echo Creating .env file from template...
    copy .env.example .env
    echo.
    echo IMPORTANT: Edit backend\.env with your API keys!
    echo - Groq API key from https://console.groq.com/keys
    echo - Pinecone API key from https://app.pinecone.io/
    echo.
    pause
)

echo Installing Python dependencies...
pip install -r requirements.txt
echo.

echo Step 4: Ingesting documents...
python ingest_documents.py
if %errorlevel% neq 0 (
    echo ERROR: Document ingestion failed. Check your API keys in .env
    pause
    exit /b 1
)
echo.

cd ..

echo Step 5: Setting up frontend...
cd frontend
if not exist node_modules (
    echo Installing Node dependencies...
    call npm install
)
cd ..

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To start the application:
echo.
echo 1. Backend:  cd backend ^&^& python main.py
echo 2. Frontend: cd frontend ^&^& npm start
echo.
echo Then open http://localhost:3000 in your browser
echo.
pause

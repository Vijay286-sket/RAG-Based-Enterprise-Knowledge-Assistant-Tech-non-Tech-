#!/bin/bash

echo "========================================"
echo "Enterprise Knowledge Assistant Setup"
echo "========================================"
echo ""

echo "Step 1: Checking Python..."
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python not found. Please install Python 3.9+"
    exit 1
fi
python3 --version
echo ""

echo "Step 2: Checking Node.js..."
if ! command -v node &> /dev/null; then
    echo "ERROR: Node.js not found. Please install Node.js 16+"
    exit 1
fi
node --version
echo ""

echo "Step 3: Setting up backend..."
cd backend
if [ ! -f .env ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo ""
    echo "IMPORTANT: Edit backend/.env with your API keys!"
    echo "- Groq API key from https://console.groq.com/keys"
    echo "- Pinecone API key from https://app.pinecone.io/"
    echo ""
    read -p "Press enter after updating .env file..."
fi

echo "Installing Python dependencies..."
pip3 install -r requirements.txt
echo ""

echo "Step 4: Ingesting documents..."
python3 ingest_documents.py
if [ $? -ne 0 ]; then
    echo "ERROR: Document ingestion failed. Check your API keys in .env"
    exit 1
fi
echo ""

cd ..

echo "Step 5: Setting up frontend..."
cd frontend
if [ ! -d node_modules ]; then
    echo "Installing Node dependencies..."
    npm install
fi
cd ..

echo ""
echo "========================================"
echo "Setup Complete!"
echo "========================================"
echo ""
echo "To start the application:"
echo ""
echo "1. Backend:  cd backend && python3 main.py"
echo "2. Frontend: cd frontend && npm start"
echo ""
echo "Then open http://localhost:3000 in your browser"
echo ""

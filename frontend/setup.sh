#!/bin/bash

# Setup Script for MCP Task Analytics Frontend

echo "🚀 MCP Task Analytics - Frontend Setup"
echo "======================================"
echo ""

# Check Node.js version
echo "Checking Node.js version..."
NODE_VERSION=$(node --version 2>&1)
if [[ $NODE_VERSION == v18* ]] || [[ $NODE_VERSION == v19* ]] || [[ $NODE_VERSION == v20* ]] || [[ $NODE_VERSION == v21* ]]; then
    echo "✅ Node.js version OK: $NODE_VERSION"
else
    echo "❌ Node.js 18+ required. Current: $NODE_VERSION"
    exit 1
fi

# Install dependencies
echo ""
echo "Installing npm dependencies..."
npm install
if [ $? -eq 0 ]; then
    echo "✅ Dependencies installed"
else
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo ""
echo "======================================"
echo "✅ Frontend setup complete!"
echo ""
echo "Next steps:"
echo "1. Make sure backend is running on port 8000"
echo "2. Start dev server: npm run dev"
echo "3. Open browser: http://localhost:5173"
echo ""

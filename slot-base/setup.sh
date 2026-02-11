#!/bin/bash
# Quick Start Script for Stake Slot Base Game

echo "================================"
echo "  Stake Slot - Base Game Setup"
echo "================================"
echo ""

# Check if Node is installed
if ! command -v node &> /dev/null; then
    echo "❌ Node.js is not installed"
    echo "📥 Please install Node.js 22.16.0 from https://nodejs.org/"
    exit 1
fi

echo "✅ Node.js: $(node --version)"

# Check if npm is installed
if ! command -v npm &> /dev/null; then
    echo "❌ npm is not installed"
    exit 1
fi

echo "✅ npm: $(npm --version)"
echo ""

# Navigate to project
cd "$(dirname "$0")" || exit

# Install dependencies
echo "📦 Installing dependencies..."
npm install

if [ $? -ne 0 ]; then
    echo "❌ Failed to install dependencies"
    exit 1
fi

echo "✅ Dependencies installed"
echo ""

# Show next steps
echo "================================"
echo "  ✅ Setup Complete!"
echo "================================"
echo ""
echo "Next steps:"
echo ""
echo "1️⃣  Start development server:"
echo "   npm run dev"
echo ""
echo "2️⃣  Open browser:"
echo "   http://localhost:5173"
echo ""
echo "3️⃣  Play the game!"
echo "   - Click SPIN to spin"
echo "   - Adjust bet with +/- buttons"
echo "   - Try to match middle row"
echo ""
echo "4️⃣  Read documentation:"
echo "   - README_SLOT.md (quick start)"
echo "   - DEVELOPMENT.md (detailed guide)"
echo "   - EXAMPLES.md (code patterns)"
echo ""
echo "================================"
echo "  Happy gaming! 🎰"
echo "================================"

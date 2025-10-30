#!/bin/bash

# Installation script for Hello World app and paginated menu
# Run this after entering USB Mass Storage mode (double-press RESET)

set -e  # Exit on error

BADGE_MOUNT="/Volumes/BADGER"

echo "🔍 Checking if badge is mounted..."
if [ ! -d "$BADGE_MOUNT" ]; then
    echo "❌ Error: BADGER drive not found at $BADGE_MOUNT"
    echo "Please enter USB Mass Storage mode:"
    echo "  1. Connect badge via USB-C"
    echo "  2. Press RESET button twice (double-click)"
    echo "  3. Wait for BADGER drive to appear"
    exit 1
fi

echo "✓ Badge found at $BADGE_MOUNT"
echo ""

# Check if required files exist
echo "🔍 Checking local files..."
if [ ! -d "hello_world" ]; then
    echo "❌ Error: hello_world directory not found"
    exit 1
fi

if [ ! -f "menu_paginated.py" ]; then
    echo "❌ Error: menu_paginated.py not found"
    exit 1
fi

echo "✓ All local files found"
echo ""

# Backup original menu
echo "📦 Backing up original menu..."
if [ -f "$BADGE_MOUNT/apps/menu/__init__.py" ]; then
    if [ ! -f "$BADGE_MOUNT/apps/menu/__init__-backup.py" ]; then
        cp "$BADGE_MOUNT/apps/menu/__init__.py" "$BADGE_MOUNT/apps/menu/__init__-backup.py"
        echo "✓ Original menu backed up to __init__-backup.py"
    else
        echo "⚠️  Backup already exists, skipping"
    fi
else
    echo "⚠️  Original menu not found, skipping backup"
fi
echo ""

# Install Hello World app
echo "📱 Installing Hello World app..."
if [ -d "$BADGE_MOUNT/apps/hello_world" ]; then
    echo "⚠️  hello_world already exists, removing old version..."
    rm -rf "$BADGE_MOUNT/apps/hello_world"
fi

cp -r hello_world "$BADGE_MOUNT/apps/"
echo "✓ Hello World app installed"
echo ""

# Install paginated menu
echo "📋 Installing paginated menu..."
cp menu_paginated.py "$BADGE_MOUNT/apps/menu/__init__.py"
echo "✓ Paginated menu installed"
echo ""

# Verify installation
echo "🔍 Verifying installation..."
if [ -d "$BADGE_MOUNT/apps/hello_world" ] && \
   [ -f "$BADGE_MOUNT/apps/hello_world/__init__.py" ] && \
   [ -f "$BADGE_MOUNT/apps/hello_world/icon.png" ]; then
    echo "✓ Hello World app files verified"
else
    echo "❌ Error: Hello World app files missing"
    exit 1
fi

if [ -f "$BADGE_MOUNT/apps/menu/__init__.py" ]; then
    echo "✓ Menu file verified"
else
    echo "❌ Error: Menu file missing"
    exit 1
fi
echo ""

echo "✅ Installation complete!"
echo ""
echo "Next steps:"
echo "  1. Eject the BADGER drive safely (Cmd+E in Finder)"
echo "  2. Press RESET button once on the badge"
echo "  3. Badge will boot into MonaOS with pagination"
echo "  4. Navigate to 'hello_world' and press B to launch"
echo ""
echo "Features:"
echo "  • Paginated menu auto-discovers all apps"
echo "  • Shows 6 apps per page with page indicator"
echo "  • Hello World has animated circle and button feedback"
echo "  • Press HOME button anytime to return to menu"

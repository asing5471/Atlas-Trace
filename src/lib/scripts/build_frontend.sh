#!/bin/bash
# Build the SvelteKit frontend and copy build output to backend static folder if needed

set -e

# Frontend project location relative to this script
FRONTEND_DIR="../../frontend"
# Destination folder inside backend for built assets
DEST_DIR="../atlastrace/dashboard/frontend_build"

echo "Building frontend..."
cd "$FRONTEND_DIR"
npm install
npm run build

echo "Copying build to backend..."
rm -rf "$DEST_DIR"
mkdir -p "$DEST_DIR"
cp -r build/* "$DEST_DIR"

echo "Frontend build completed and copied to $DEST_DIR"

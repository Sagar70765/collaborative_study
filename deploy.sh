#!/bin/bash

# Deployment script for Collaborative Study Notes application

echo "🚀 Starting deployment process..."

# Kill existing processes
echo "🔧 Cleaning up existing processes..."
pkill -f "python manage.py runserver"
pkill -f "npm start"

# Start Django backend
echo "🐍 Starting Django backend..."
cd /mnt/okcomputer/output/collaborative-study
python manage.py runserver 0.0.0.0:8001 &
sleep 5

# Start React frontend
echo "⚛️ Starting React frontend..."
cd /mnt/okcomputer/output/collaborative-study/frontend
npm start &
sleep 10

echo "✅ Deployment complete!"
echo "🌐 Frontend: http://localhost:3000"
echo "🔗 Backend API: http://localhost:8001/api/"
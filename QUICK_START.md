# 🚀 Quick Start Guide

## Option 1: Using Batch Scripts (Windows - Easiest)

### Step 1: Start the Backend
1. Double-click `start-backend.bat`
2. Wait for the message: "Server running on http://localhost:5000"
3. Keep this window open

### Step 2: Start the Frontend
1. Double-click `start-frontend.bat`
2. Your browser will automatically open to http://localhost:3000
3. Keep this window open

### Step 3: Start Learning!
1. Enter your name and a unique user ID
2. Click "Start Learning"
3. Ask any question and get instant AI-powered answers!

---

## Option 2: Manual Setup

### Backend Setup
```bash
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### Frontend Setup (in a new terminal)
```bash
cd frontend
npm install
npm run dev
```

---

## 🎯 What to Try

### Example Questions:
- "What is a derivative?"
- "Explain Newton's first law"
- "What is Python?"
- "What is the quadratic formula?"
- "What was the Renaissance?"

### Features to Explore:
1. **Ask Questions Tab**: Chat with the AI and get instant answers
2. **Recommendations Tab**: See personalized study suggestions
3. **Progress Tab**: Track your learning statistics and streaks

---

## 🔧 Troubleshooting

### Backend won't start?
- Make sure Python 3.8+ is installed: `python --version`
- Try: `pip install --upgrade pip`

### Frontend won't start?
- Make sure Node.js 16+ is installed: `node --version`
- Delete `node_modules` folder and run `npm install` again

### Can't connect to backend?
- Ensure backend is running on port 5000
- Check for firewall blocking localhost connections

---

## 📚 Need Help?

Check the main README.md for detailed documentation and API information.

**Happy Learning! 🎓**

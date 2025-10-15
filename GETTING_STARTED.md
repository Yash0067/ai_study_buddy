# 🎓 Getting Started with AI Study Buddy

Welcome to your personal AI-powered learning companion! This guide will help you get up and running in minutes.

---

## 🚀 Quick Start (3 Steps)

### Step 1: Start the Backend Server
**Double-click** `start-backend.bat`

You should see:
```
Starting AI Study Buddy Backend...
Creating virtual environment...
Installing dependencies...
🧠 AI Study Buddy Backend Starting...
📚 Knowledge base loaded
🚀 Server running on http://localhost:5000
```

✅ **Keep this window open!**

---

### Step 2: Start the Frontend
**Double-click** `start-frontend.bat`

You should see:
```
Starting AI Study Buddy Frontend...
Installing dependencies...
Starting Vite dev server on http://localhost:3000

  VITE ready in 1234 ms
  ➜  Local:   http://localhost:3000/
```

✅ **Your browser will automatically open!**

---

### Step 3: Create Your Account
1. Enter your **name** (e.g., "John Doe")
2. Choose a **user ID** (e.g., "john123")
3. Click **"Start Learning"**

🎉 **You're ready to learn!**

---

## 💡 What to Do First

### 1. Ask Your First Question
Try these examples:
- "What is a derivative?"
- "Explain Newton's first law"
- "What is Python?"
- "What is the quadratic formula?"

### 2. Explore the Interface

**📱 Chat Tab** (Default)
- Ask any question
- Get instant AI answers
- See confidence scores
- Browse topics in sidebar

**🎯 Recommendations Tab**
- View personalized study suggestions
- See priority levels (high/medium/low)
- Estimated time for each topic
- Based on your learning patterns

**📊 Progress Tab**
- Track total study sessions
- Monitor study time
- Check your streak 🔥
- View average scores
- See topics you've studied

---

## 🎮 How to Use Each Feature

### Asking Questions

1. **Type your question** in the chat box
2. **Press Enter** or click the send button
3. **Read the answer** with confidence score
4. **See the category** (e.g., mathematics/calculus)

**Tips:**
- Ask specific questions for better answers
- Check confidence scores (higher = more accurate)
- Review the category to explore related topics

---

### Understanding Recommendations

**Recommendation Types:**

🔄 **Review**
- Topics where you scored below 70%
- Focus on improving weak areas
- High priority for better understanding

🔍 **Explore**
- Based on your question history
- Related to your interests
- Medium priority for expanding knowledge

⏰ **Reminder**
- Appears after 3+ days of inactivity
- Encourages consistent learning
- High priority to maintain momentum

🚀 **Start**
- New topics to begin learning
- Progressive learning paths
- Medium/low priority

---

### Tracking Your Progress

**Key Metrics:**

📚 **Total Sessions**
- Every question = 1 session
- Shows engagement level
- Grows with each interaction

⏱️ **Study Time**
- Estimated time per session
- Total accumulated hours
- Reflects dedication

🔥 **Streak**
- Consecutive days of study
- Resets if you miss a day
- Motivates daily learning

🎯 **Average Score**
- Based on answer confidence
- Reflects understanding
- Improves with practice

📖 **Topics Studied**
- All subjects you've explored
- Shows knowledge breadth
- Tracks learning diversity

---

## 🧠 Understanding the AI

### How It Works

1. **You ask a question**
   - "What is a derivative?"

2. **AI processes it**
   - Converts to mathematical vector
   - Compares with knowledge base
   - Finds best matching answer

3. **Returns answer with confidence**
   - Answer: "A derivative represents..."
   - Confidence: 95%
   - Category: mathematics/calculus

### Confidence Scores

- **90-100%**: Excellent match, very accurate
- **70-89%**: Good match, reliable answer
- **50-69%**: Fair match, generally correct
- **Below 50%**: Low confidence, use with caution

---

## 📚 Available Topics

### Mathematics
- **Algebra**: Equations, formulas, variables
- **Calculus**: Derivatives, integration, limits

### Science
- **Physics**: Laws of motion, energy, forces
- **Chemistry**: Atoms, molecules, reactions

### Programming
- **Python**: Syntax, data structures, OOP
- **Algorithms**: Complexity, searching, sorting

### History
- **World History**: Events, figures, eras

### Language Arts
- **English**: Grammar, writing, literature

**Total: 50+ questions** (and growing!)

---

## 🎯 Learning Tips

### Maximize Your Learning

1. **Ask Regularly**
   - Daily questions build streaks
   - Consistent learning improves retention
   - Explore different topics

2. **Follow Recommendations**
   - Review weak areas first
   - Explore interest-based topics
   - Try new subjects progressively

3. **Track Progress**
   - Check stats regularly
   - Celebrate milestones
   - Identify patterns

4. **Stay Curious**
   - Ask follow-up questions
   - Explore related topics
   - Build on previous knowledge

---

## 🔧 Troubleshooting

### Backend Won't Start?

**Problem**: Python not found
**Solution**: Install Python 3.8+ from python.org

**Problem**: Dependencies fail to install
**Solution**: 
```bash
cd backend
python -m pip install --upgrade pip
pip install -r requirements.txt
```

---

### Frontend Won't Start?

**Problem**: Node.js not found
**Solution**: Install Node.js 16+ from nodejs.org

**Problem**: Dependencies fail to install
**Solution**:
```bash
cd frontend
npm cache clean --force
npm install
```

---

### Can't Connect to Backend?

**Problem**: "Network Error" or "Failed to fetch"
**Solution**:
1. Ensure backend is running (check terminal)
2. Verify it's on port 5000
3. Check firewall settings
4. Try restarting both servers

---

### Questions Not Working?

**Problem**: No answer or error message
**Solution**:
1. Check backend terminal for errors
2. Try rephrasing your question
3. Ensure question is in English
4. Check if backend is still running

---

## 📖 Example Learning Session

### Session 1: Mathematics (15 minutes)

1. **Start**: "What is a quadratic equation?"
   - Answer received with 92% confidence
   - Category: mathematics/algebra

2. **Follow-up**: "What is the quadratic formula?"
   - Answer received with 95% confidence
   - Building on previous knowledge

3. **Check Progress**: View stats
   - 2 sessions completed
   - 10 minutes study time
   - 1 day streak started

4. **View Recommendations**
   - "Explore mathematics/algebra" appears
   - Based on your interest

---

### Session 2: Science (10 minutes)

1. **New Topic**: "What is Newton's first law?"
   - Answer received with 94% confidence
   - Category: science/physics

2. **Related**: "What is energy?"
   - Expanding physics knowledge
   - 90% confidence

3. **Progress Update**
   - 4 total sessions
   - 20 minutes study time
   - 2 topics studied (math, science)

---

## 🎨 Interface Guide

### Navigation

**Header**
- Logo and welcome message
- Streak counter (🔥)
- Total sessions badge

**Tabs**
- 💬 Ask Questions
- 🎯 Recommendations
- 📊 Progress

**Chat Sidebar**
- Browse available topics
- See question counts
- Click to explore

---

## 🔐 Privacy & Data

### What's Stored Locally

**Backend (JSON files)**
- Your user profile
- Study session history
- Topic preferences

**Frontend (Browser)**
- User ID and name
- Auto-login token

### What's NOT Stored
- No personal information
- No passwords
- No payment data
- No tracking cookies

**Your data stays on your computer!**

---

## 🚀 Next Steps

### After Your First Session

1. **Set a Goal**
   - Daily question target
   - Topics to master
   - Streak to maintain

2. **Explore Topics**
   - Try different subjects
   - Follow recommendations
   - Build diverse knowledge

3. **Track Progress**
   - Check stats daily
   - Celebrate achievements
   - Identify improvements

4. **Stay Consistent**
   - Daily learning habit
   - Maintain your streak
   - Review weak areas

---

## 📞 Need More Help?

### Documentation
- **README.md**: Full project overview
- **FEATURES.md**: Detailed feature explanations
- **ARCHITECTURE.md**: Technical details
- **PROJECT_STRUCTURE.md**: Code organization

### Common Questions

**Q: Can I add my own questions?**
A: Yes! Edit `backend/app.py` → `load_knowledge_base()` method

**Q: Can I use this offline?**
A: Yes! All data is local, no internet required

**Q: Can I export my progress?**
A: Yes! Check `backend/data/` folder for JSON files

**Q: Can I reset my progress?**
A: Yes! Delete files in `backend/data/` folder

---

## 🎉 You're All Set!

**Start your learning journey now:**

1. ✅ Backend running on port 5000
2. ✅ Frontend open in browser
3. ✅ Account created
4. ✅ Ready to learn!

**Ask your first question and watch the magic happen! 🧠✨**

---

**Happy Learning! 🎓**

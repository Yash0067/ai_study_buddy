# 🧠 AI Study Buddy

An ML-powered educational tool that personalizes learning experiences and provides intelligent study recommendations. Ask any question and get instant, accurate answers powered by machine learning!

## ✨ Features

- **🤖 AI-Powered Question Answering**: Get instant answers to questions across multiple subjects using TF-IDF similarity matching
- **📊 Personalized Recommendations**: ML algorithms analyze your study patterns and suggest topics based on your interests and weak areas
- **📈 Progress Tracking**: Monitor your learning journey with comprehensive statistics and analytics
- **🔥 Study Streaks**: Stay motivated with daily study streak tracking
- **🎯 Smart Topic Suggestions**: Discover new topics based on your learning history
- **💡 Multi-Subject Support**: Mathematics, Science, Programming, History, Language Arts, and more
- **🎨 Modern UI**: Beautiful, responsive interface built with React and modern design principles

## 🛠️ Tech Stack

### Backend
- **Python 3.8+**
- **Flask**: Web framework
- **scikit-learn**: Machine learning (TF-IDF vectorization, cosine similarity)
- **NumPy**: Numerical computations
- **Flask-CORS**: Cross-origin resource sharing

### Frontend
- **React 18**: UI framework
- **Vite**: Build tool and dev server
- **Lucide React**: Beautiful icons
- **Modern CSS**: Custom styling with CSS variables

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- Node.js 16 or higher
- npm or yarn

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment (recommended):
```bash
python -m venv venv
```

3. Activate the virtual environment:
- Windows:
  ```bash
  venv\Scripts\activate
  ```
- macOS/Linux:
  ```bash
  source venv/bin/activate
  ```

4. Install dependencies:
```bash
pip install -r requirements.txt
```

5. Run the backend server:
```bash
python app.py
```

The backend will start on `http://localhost:5000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will start on `http://localhost:3000`

## 🚀 Usage

1. **Start Both Servers**: Make sure both backend (port 5000) and frontend (port 3000) are running

2. **Create an Account**: 
   - Enter your name and choose a unique user ID
   - Click "Start Learning"

3. **Ask Questions**:
   - Type any question in the chat interface
   - Get instant AI-powered answers with confidence scores
   - Questions are categorized automatically

4. **View Recommendations**:
   - Navigate to the "Recommendations" tab
   - See personalized study suggestions based on your activity
   - Recommendations include topics to review, explore, or start

5. **Track Progress**:
   - Check the "Progress" tab for comprehensive statistics
   - View total study time, sessions, streaks, and average scores
   - See your recent activity and topics studied

## 🧪 Example Questions

Try asking:
- "What is a derivative?"
- "Explain Newton's first law"
- "What is Python?"
- "What is the quadratic formula?"
- "What was the Renaissance?"
- "What is a metaphor?"

## 📚 Knowledge Base

The AI Study Buddy includes a comprehensive knowledge base covering:

- **Mathematics**: Algebra, Calculus
- **Science**: Physics, Chemistry
- **Programming**: Python, Algorithms
- **History**: World History
- **Language Arts**: English Grammar, Literary Devices

## 🔧 Configuration

### Backend Configuration
- Port: `5000` (can be changed in `app.py`)
- Data storage: `backend/data/` directory
- CORS: Enabled for `http://localhost:3000`

### Frontend Configuration
- Port: `3000` (can be changed in `vite.config.js`)
- API URL: `http://localhost:5000/api` (configured in `App.jsx`)

## 📊 API Endpoints

- `GET /api/health` - Health check
- `POST /api/user/register` - Register a new user
- `POST /api/ask` - Ask a question
- `GET /api/recommendations/<user_id>` - Get personalized recommendations
- `POST /api/session/track` - Track a study session
- `GET /api/stats/<user_id>` - Get user statistics
- `GET /api/topics` - Get available topics

## 🎨 Features in Detail

### Machine Learning Components

1. **TF-IDF Vectorization**: Converts questions into numerical vectors for comparison
2. **Cosine Similarity**: Finds the most similar question in the knowledge base
3. **Confidence Scoring**: Provides confidence levels for answers
4. **Pattern Recognition**: Analyzes study patterns to identify weak areas
5. **Interest Tracking**: Monitors topics of interest based on question history

### Personalization Features

- **Adaptive Recommendations**: Suggests topics based on performance and interests
- **Weak Area Detection**: Identifies subjects needing more practice
- **Time-Based Reminders**: Encourages regular study habits
- **Progressive Learning**: Recommends new topics based on mastery

## 🔒 Data Persistence

User data is stored locally in JSON files:
- `users.json`: User profiles
- `sessions.json`: Study session history
- `preferences.json`: User preferences and interests

## 🚀 Future Enhancements

- [ ] Add more subjects and topics
- [ ] Implement spaced repetition algorithm
- [ ] Add quiz generation
- [ ] Support for multimedia content
- [ ] Mobile app version
- [ ] Social features (study groups, leaderboards)
- [ ] Integration with external educational APIs
- [ ] Advanced NLP for better question understanding

## 🤝 Contributing

Contributions are welcome! Feel free to:
- Add more questions to the knowledge base
- Improve ML algorithms
- Enhance UI/UX
- Fix bugs
- Add new features

## 📝 License

This project is open source and available for educational purposes.

## 🙏 Acknowledgments

- Built with modern web technologies
- Inspired by the need for personalized education
- Powered by machine learning and AI

---

**Happy Learning! 🎓**

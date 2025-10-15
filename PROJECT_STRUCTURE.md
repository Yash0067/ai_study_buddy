# 📁 Project Structure

```
ai-study-buddy/
├── backend/                      # Python Flask Backend
│   ├── app.py                   # Main Flask application with ML logic
│   ├── requirements.txt         # Python dependencies
│   ├── data/                    # Auto-created data storage
│   │   ├── users.json          # User profiles
│   │   ├── sessions.json       # Study session history
│   │   └── preferences.json    # User preferences and interests
│   └── venv/                    # Virtual environment (auto-created)
│
├── frontend/                     # React Frontend
│   ├── src/
│   │   ├── App.jsx             # Main React component
│   │   ├── App.css             # Styling for the app
│   │   ├── main.jsx            # React entry point
│   │   └── index.css           # Global styles
│   ├── index.html              # HTML template
│   ├── package.json            # Node dependencies
│   ├── vite.config.js          # Vite configuration
│   └── node_modules/           # Node packages (auto-created)
│
├── start-backend.bat            # Windows script to start backend
├── start-frontend.bat           # Windows script to start frontend
├── README.md                    # Main documentation
├── QUICK_START.md              # Quick start guide
├── PROJECT_STRUCTURE.md        # This file
└── .gitignore                  # Git ignore rules
```

## 🔍 File Descriptions

### Backend Files

#### `app.py` (Main Backend Logic)
- **StudyBuddy Class**: Core ML engine
  - `load_knowledge_base()`: Loads comprehensive Q&A database
  - `answer_question()`: ML-powered question answering using TF-IDF
  - `get_personalized_recommendations()`: Generates study suggestions
  - `track_study_session()`: Records user activity
  - `calculate_streak()`: Computes daily study streaks
  - `get_user_stats()`: Provides comprehensive analytics

- **API Routes**:
  - `/api/health`: Server health check
  - `/api/user/register`: User registration
  - `/api/ask`: Question answering endpoint
  - `/api/recommendations/<user_id>`: Get recommendations
  - `/api/session/track`: Track study sessions
  - `/api/stats/<user_id>`: Get user statistics
  - `/api/topics`: Get available topics

#### `requirements.txt`
- Flask 3.0.0: Web framework
- flask-cors 4.0.0: CORS support
- numpy 1.26.2: Numerical operations
- scikit-learn 1.3.2: ML algorithms (TF-IDF, cosine similarity)

### Frontend Files

#### `App.jsx` (Main React Component)
- **State Management**:
  - User authentication and profile
  - Chat history and messages
  - Recommendations and statistics
  - Active tab navigation

- **Features**:
  - Login/Registration system
  - Real-time chat interface
  - Personalized recommendations display
  - Progress tracking dashboard
  - Topic browsing

#### `App.css` (Styling)
- Modern dark theme with CSS variables
- Responsive grid layouts
- Smooth animations and transitions
- Custom scrollbars
- Mobile-responsive design

#### `package.json`
- React 18.2.0: UI framework
- lucide-react 0.294.0: Icon library
- Vite 5.0.8: Build tool and dev server

## 🧠 Machine Learning Components

### TF-IDF Vectorization
- Converts text questions into numerical vectors
- Captures importance of words in questions
- Enables semantic similarity matching

### Cosine Similarity
- Measures similarity between question vectors
- Finds best matching answer from knowledge base
- Returns confidence score (0-1)

### Personalization Algorithm
1. **Interest Tracking**: Monitors topics user asks about
2. **Performance Analysis**: Identifies weak areas (low scores)
3. **Pattern Recognition**: Analyzes study frequency and duration
4. **Adaptive Recommendations**: Suggests relevant topics

## 📊 Data Flow

```
User asks question
    ↓
Frontend sends to /api/ask
    ↓
Backend vectorizes question (TF-IDF)
    ↓
Computes similarity with knowledge base
    ↓
Returns best match with confidence
    ↓
Tracks session and updates preferences
    ↓
Frontend displays answer
    ↓
Updates recommendations based on new data
```

## 🎨 UI Components

### Login Screen
- Name and User ID input
- Gradient design with brain icon
- Form validation

### Main Dashboard
- Header with user stats (streak, sessions)
- Tab navigation (Chat, Recommendations, Progress)
- Responsive layout

### Chat Interface
- Sidebar with available topics
- Message history with confidence scores
- Input form with send button
- Example questions for new users

### Recommendations Panel
- Grid of recommendation cards
- Priority badges (high, medium, low)
- Estimated time for each topic
- Categorized by type (review, explore, start)

### Progress Dashboard
- Statistics cards with icons
- Total sessions, study time, streak, average score
- Topics studied badges
- Recent activity timeline

## 🔐 Data Storage

### users.json
```json
{
  "user123": {
    "name": "John Doe",
    "created_at": "2024-01-15T10:30:00",
    "level": 1,
    "xp": 0
  }
}
```

### sessions.json
```json
{
  "user123": [
    {
      "topic": "mathematics/algebra",
      "duration": 25,
      "score": 85.5,
      "timestamp": "2024-01-15T10:30:00"
    }
  ]
}
```

### preferences.json
```json
{
  "user123": {
    "interests": {
      "mathematics/algebra": 5,
      "programming/python": 3
    },
    "difficulty": "medium"
  }
}
```

## 🚀 Extending the Application

### Adding New Topics
Edit `app.py` → `load_knowledge_base()` method:
```python
'new_category': {
    'subcategory': [
        {'q': 'Question?', 'a': 'Answer'},
    ]
}
```

### Adding New API Endpoints
Add route in `app.py`:
```python
@app.route('/api/new-endpoint', methods=['GET'])
def new_endpoint():
    return jsonify({'data': 'value'})
```

### Customizing UI Theme
Edit CSS variables in `App.css`:
```css
:root {
  --primary: #6366f1;
  --bg-primary: #0f172a;
  /* ... */
}
```

## 📈 Performance Considerations

- **TF-IDF Caching**: Vectorizer is reused for efficiency
- **Local Storage**: User data persisted in browser
- **Lazy Loading**: Components render on-demand
- **Optimized Queries**: Minimal API calls with batching

## 🔒 Security Notes

- No sensitive data stored
- CORS configured for localhost only
- Input sanitization on backend
- Client-side validation

---

**For detailed usage instructions, see README.md**
**For quick setup, see QUICK_START.md**

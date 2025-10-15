# 🏗️ AI Study Buddy - System Architecture

## 📐 High-Level Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        USER INTERFACE                        │
│                     (React Frontend)                         │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐   │
│  │   Chat   │  │  Recom-  │  │ Progress │  │  Topics  │   │
│  │Interface │  │mendations│  │ Tracking │  │ Browser  │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘   │
└─────────────────────────────────────────────────────────────┘
                            ↕ HTTP/JSON
┌─────────────────────────────────────────────────────────────┐
│                       API GATEWAY                            │
│                     (Flask Routes)                           │
│  /api/ask  /api/recommendations  /api/stats  /api/topics   │
└─────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────┐
│                    BUSINESS LOGIC                            │
│                   (StudyBuddy Class)                         │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │   Question   │  │Personalization│  │   Progress   │     │
│  │  Answering   │  │    Engine     │  │   Tracker    │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────┐
│                    MACHINE LEARNING                          │
│                  (scikit-learn)                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │     TF-IDF   │  │   Cosine     │  │   Pattern    │     │
│  │ Vectorization│  │  Similarity  │  │ Recognition  │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
                            ↕
┌─────────────────────────────────────────────────────────────┐
│                      DATA LAYER                              │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │  Knowledge   │  │    User      │  │   Session    │     │
│  │    Base      │  │   Profiles   │  │   History    │     │
│  │  (In-Memory) │  │ (users.json) │  │(sessions.json)│    │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
└─────────────────────────────────────────────────────────────┘
```

---

## 🔄 Request Flow Diagram

### Question Answering Flow

```
User Types Question
        ↓
┌───────────────────┐
│  React Frontend   │
│  - Validate input │
│  - Show loading   │
└───────────────────┘
        ↓ POST /api/ask
┌───────────────────┐
│   Flask Route     │
│  - Parse JSON     │
│  - Extract params │
└───────────────────┘
        ↓
┌───────────────────┐
│  StudyBuddy Class │
│  answer_question()│
└───────────────────┘
        ↓
┌───────────────────────────────────┐
│     ML Processing                 │
│  1. Load knowledge base           │
│  2. Extract all Q&A pairs         │
│  3. Vectorize with TF-IDF         │
│  4. Compute cosine similarity     │
│  5. Find best match               │
│  6. Calculate confidence          │
└───────────────────────────────────┘
        ↓
┌───────────────────┐
│  Track Interest   │
│  - Update prefs   │
│  - Save to JSON   │
└───────────────────┘
        ↓ JSON Response
┌───────────────────┐
│  React Frontend   │
│  - Display answer │
│  - Show confidence│
│  - Update chat    │
└───────────────────┘
```

---

## 🧠 ML Pipeline Architecture

### TF-IDF Vectorization Process

```
Input Question: "What is a derivative?"
        ↓
┌─────────────────────────────────┐
│     Text Preprocessing          │
│  - Convert to lowercase         │
│  - Remove punctuation           │
│  - Tokenize words               │
└─────────────────────────────────┘
        ↓
["what", "is", "a", "derivative"]
        ↓
┌─────────────────────────────────┐
│     TF-IDF Transformation       │
│  - Calculate term frequency     │
│  - Calculate inverse doc freq   │
│  - Create vector representation │
└─────────────────────────────────┘
        ↓
Vector: [0.0, 0.0, 0.0, 0.8, ...]
        ↓
┌─────────────────────────────────┐
│    Similarity Computation       │
│  - Compare with all KB vectors  │
│  - Calculate cosine similarity  │
│  - Find maximum similarity      │
└─────────────────────────────────┘
        ↓
Best Match: 0.95 similarity
        ↓
Return Answer + Confidence
```

---

## 📊 Data Flow Architecture

### User Session Lifecycle

```
┌──────────────┐
│  User Login  │
│  (or Create) │
└──────────────┘
        ↓
┌──────────────────────────────┐
│  Check localStorage          │
│  - Existing user? Auto-login │
│  - New user? Register        │
└──────────────────────────────┘
        ↓
┌──────────────────────────────┐
│  Load User Data              │
│  - Fetch recommendations     │
│  - Fetch statistics          │
│  - Fetch topics              │
└──────────────────────────────┘
        ↓
┌──────────────────────────────┐
│  User Interaction            │
│  - Ask questions             │
│  - View recommendations      │
│  - Check progress            │
└──────────────────────────────┘
        ↓
┌──────────────────────────────┐
│  Track Activity              │
│  - Save session data         │
│  - Update preferences        │
│  - Calculate new stats       │
└──────────────────────────────┘
        ↓
┌──────────────────────────────┐
│  Generate Recommendations    │
│  - Analyze patterns          │
│  - Identify weak areas       │
│  - Suggest topics            │
└──────────────────────────────┘
```

---

## 🗄️ Data Model

### Entity Relationship

```
┌─────────────────┐
│      USER       │
├─────────────────┤
│ user_id (PK)    │
│ name            │
│ created_at      │
│ level           │
│ xp              │
└─────────────────┘
        │
        │ 1:N
        ↓
┌─────────────────┐
│    SESSION      │
├─────────────────┤
│ user_id (FK)    │
│ topic           │
│ duration        │
│ score           │
│ timestamp       │
└─────────────────┘
        │
        │ 1:N
        ↓
┌─────────────────┐
│  PREFERENCES    │
├─────────────────┤
│ user_id (FK)    │
│ interests {}    │
│ difficulty      │
└─────────────────┘
```

### JSON Schema

```json
// users.json
{
  "user_id": {
    "name": "string",
    "created_at": "ISO8601",
    "level": "integer",
    "xp": "integer"
  }
}

// sessions.json
{
  "user_id": [
    {
      "topic": "string",
      "duration": "integer (minutes)",
      "score": "float (0-100)",
      "timestamp": "ISO8601"
    }
  ]
}

// preferences.json
{
  "user_id": {
    "interests": {
      "topic": "integer (count)"
    },
    "difficulty": "string (easy|medium|hard)"
  }
}
```

---

## 🔧 Component Architecture

### Frontend Components

```
App.jsx (Root)
├── LoginScreen
│   ├── LoginForm
│   └── BrainIcon
│
├── Header
│   ├── Logo
│   ├── UserInfo
│   └── StatsBadges
│
├── TabNavigation
│   ├── ChatTab
│   ├── RecommendationsTab
│   └── ProgressTab
│
└── ContentArea
    ├── ChatContainer
    │   ├── TopicsSidebar
    │   │   └── TopicCard[]
    │   └── ChatMain
    │       ├── MessageList
    │       │   └── Message[]
    │       └── InputForm
    │
    ├── RecommendationsContainer
    │   └── RecommendationCard[]
    │
    └── ProgressContainer
        ├── StatsGrid
        │   └── StatCard[]
        ├── TopicsBadges
        └── ActivityList
```

### Backend Components

```
app.py
├── Flask App
│   ├── CORS Configuration
│   └── Route Definitions
│
├── StudyBuddy Class
│   ├── __init__()
│   ├── load_knowledge_base()
│   ├── load_data()
│   ├── save_data()
│   ├── answer_question()
│   ├── get_personalized_recommendations()
│   ├── track_study_session()
│   ├── calculate_streak()
│   └── get_user_stats()
│
└── API Routes
    ├── /api/health
    ├── /api/user/register
    ├── /api/ask
    ├── /api/recommendations/<user_id>
    ├── /api/session/track
    ├── /api/stats/<user_id>
    └── /api/topics
```

---

## 🔐 Security Architecture

### Security Layers

```
┌─────────────────────────────────┐
│     Input Validation            │
│  - Type checking                │
│  - Required fields              │
│  - Sanitization                 │
└─────────────────────────────────┘
        ↓
┌─────────────────────────────────┐
│     CORS Protection             │
│  - Allowed origins              │
│  - HTTP methods                 │
│  - Headers validation           │
└─────────────────────────────────┘
        ↓
┌─────────────────────────────────┐
│     Data Isolation              │
│  - User-specific data           │
│  - No cross-user access         │
│  - Local storage only           │
└─────────────────────────────────┘
        ↓
┌─────────────────────────────────┐
│     Error Handling              │
│  - Try-catch blocks             │
│  - Graceful degradation         │
│  - User-friendly messages       │
└─────────────────────────────────┘
```

---

## ⚡ Performance Optimization

### Optimization Strategies

```
Frontend:
├── React.memo for components
├── useMemo for expensive calculations
├── Lazy loading for routes
├── Debounced input handling
└── Optimized re-renders

Backend:
├── Vectorizer reuse (not recreated)
├── In-memory knowledge base
├── Efficient numpy operations
├── Minimal file I/O
└── JSON caching

Network:
├── Batched API calls
├── Compressed responses
├── HTTP keep-alive
└── Minimal payload size
```

---

## 🔄 State Management

### React State Flow

```
App Component State
├── userId (string)
├── userName (string)
├── isLoggedIn (boolean)
├── question (string)
├── chatHistory (array)
├── recommendations (array)
├── stats (object)
├── topics (array)
├── loading (boolean)
└── activeTab (string)

State Updates:
- User login → Update userId, userName, isLoggedIn
- Ask question → Add to chatHistory, update loading
- Receive answer → Add to chatHistory, update stats
- Switch tab → Update activeTab
- Load data → Update recommendations, stats, topics
```

---

## 🚀 Deployment Architecture

### Development Setup

```
┌─────────────────┐     ┌─────────────────┐
│   Frontend      │     │    Backend      │
│   Vite Dev      │     │   Flask Dev     │
│   Port: 3000    │────▶│   Port: 5000    │
│   Hot Reload    │     │   Debug Mode    │
└─────────────────┘     └─────────────────┘
        │                       │
        ↓                       ↓
┌─────────────────┐     ┌─────────────────┐
│   Browser       │     │   Data Files    │
│   localStorage  │     │   JSON Storage  │
└─────────────────┘     └─────────────────┘
```

### Production Ready (Future)

```
┌─────────────────┐
│   Load Balancer │
└─────────────────┘
        │
        ├──────────────┬──────────────┐
        ↓              ↓              ↓
┌──────────┐   ┌──────────┐   ┌──────────┐
│ Frontend │   │ Frontend │   │ Frontend │
│ Instance │   │ Instance │   │ Instance │
└──────────┘   └──────────┘   └──────────┘
        │              │              │
        └──────────────┴──────────────┘
                    ↓
        ┌──────────────────────┐
        │   API Gateway        │
        └──────────────────────┘
                    ↓
        ┌──────────────────────┐
        │   Backend Cluster    │
        └──────────────────────┘
                    ↓
        ┌──────────────────────┐
        │   Database           │
        │   (PostgreSQL/MongoDB)│
        └──────────────────────┘
```

---

## 📈 Scalability Considerations

### Current Limitations:
- Single-server architecture
- File-based storage
- In-memory knowledge base
- No caching layer

### Scaling Path:
1. **Database Migration**: JSON → PostgreSQL/MongoDB
2. **Caching**: Redis for sessions and recommendations
3. **Load Balancing**: Multiple backend instances
4. **CDN**: Static asset delivery
5. **Microservices**: Separate ML service
6. **Message Queue**: Async processing
7. **Monitoring**: Logging and analytics

---

**This architecture supports the current implementation and provides a clear path for future scaling.**

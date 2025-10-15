import React, { useState, useEffect } from 'react';
import { Brain, BookOpen, TrendingUp, Award, MessageCircle, Send, Sparkles, Clock, Target, Zap } from 'lucide-react';
import './App.css';

const API_URL = 'http://localhost:5000/api';

function App() {
  const [userId, setUserId] = useState('');
  const [userName, setUserName] = useState('');
  const [isLoggedIn, setIsLoggedIn] = useState(false);
  const [question, setQuestion] = useState('');
  const [chatHistory, setChatHistory] = useState([]);
  const [recommendations, setRecommendations] = useState([]);
  const [stats, setStats] = useState(null);
  const [topics, setTopics] = useState([]);
  const [loading, setLoading] = useState(false);
  const [activeTab, setActiveTab] = useState('chat');

  useEffect(() => {
    // Check for existing user in localStorage
    const savedUserId = localStorage.getItem('userId');
    const savedUserName = localStorage.getItem('userName');
    if (savedUserId && savedUserName) {
      setUserId(savedUserId);
      setUserName(savedUserName);
      setIsLoggedIn(true);
      loadUserData(savedUserId);
    }
  }, []);

  useEffect(() => {
    if (isLoggedIn) {
      loadTopics();
    }
  }, [isLoggedIn]);

  const loadUserData = async (uid) => {
    try {
      const [recsRes, statsRes] = await Promise.all([
        fetch(`${API_URL}/recommendations/${uid}`),
        fetch(`${API_URL}/stats/${uid}`)
      ]);
      
      if (recsRes.ok) {
        const recsData = await recsRes.json();
        setRecommendations(recsData.recommendations || []);
      }
      
      if (statsRes.ok) {
        const statsData = await statsRes.json();
        setStats(statsData);
      }
    } catch (error) {
      console.error('Error loading user data:', error);
    }
  };

  const loadTopics = async () => {
    try {
      const response = await fetch(`${API_URL}/topics`);
      if (response.ok) {
        const data = await response.json();
        setTopics(data.topics || []);
      }
    } catch (error) {
      console.error('Error loading topics:', error);
    }
  };

  const handleLogin = async (e) => {
    e.preventDefault();
    if (!userId.trim() || !userName.trim()) return;

    try {
      const response = await fetch(`${API_URL}/user/register`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ user_id: userId, name: userName })
      });

      if (response.ok) {
        localStorage.setItem('userId', userId);
        localStorage.setItem('userName', userName);
        setIsLoggedIn(true);
        loadUserData(userId);
      }
    } catch (error) {
      console.error('Error registering user:', error);
    }
  };

  const handleAskQuestion = async (e) => {
    e.preventDefault();
    if (!question.trim()) return;

    const userMessage = { type: 'user', text: question, timestamp: new Date() };
    setChatHistory(prev => [...prev, userMessage]);
    setLoading(true);

    try {
      const response = await fetch(`${API_URL}/ask`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question, user_id: userId })
      });

      if (response.ok) {
        const data = await response.json();
        const botMessage = {
          type: 'bot',
          text: data.answer,
          confidence: data.confidence,
          category: data.category,
          timestamp: new Date()
        };
        setChatHistory(prev => [...prev, botMessage]);

        // Track session
        await fetch(`${API_URL}/session/track`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            user_id: userId,
            topic: data.category,
            duration: 5,
            score: data.confidence * 100
          })
        });

        // Refresh recommendations and stats
        loadUserData(userId);
      }
    } catch (error) {
      console.error('Error asking question:', error);
      setChatHistory(prev => [...prev, {
        type: 'bot',
        text: 'Sorry, I encountered an error. Please try again.',
        timestamp: new Date()
      }]);
    } finally {
      setLoading(false);
      setQuestion('');
    }
  };

  const formatTime = (minutes) => {
    if (minutes < 60) return `${minutes}m`;
    const hours = Math.floor(minutes / 60);
    const mins = minutes % 60;
    return `${hours}h ${mins}m`;
  };

  if (!isLoggedIn) {
    return (
      <div className="login-container">
        <div className="login-card">
          <div className="login-header">
            <Brain className="login-icon" size={48} />
            <h1>AI Study Buddy</h1>
            <p>Your personalized learning companion</p>
          </div>
          <form onSubmit={handleLogin} className="login-form">
            <div className="form-group">
              <label>Your Name</label>
              <input
                type="text"
                value={userName}
                onChange={(e) => setUserName(e.target.value)}
                placeholder="Enter your name"
                required
              />
            </div>
            <div className="form-group">
              <label>User ID</label>
              <input
                type="text"
                value={userId}
                onChange={(e) => setUserId(e.target.value)}
                placeholder="Choose a unique ID"
                required
              />
            </div>
            <button type="submit" className="login-button">
              <Sparkles size={20} />
              Start Learning
            </button>
          </form>
        </div>
      </div>
    );
  }

  return (
    <div className="app">
      <header className="header">
        <div className="header-content">
          <div className="header-left">
            <Brain className="header-icon" size={32} />
            <div>
              <h1>AI Study Buddy</h1>
              <p>Welcome back, {userName}!</p>
            </div>
          </div>
          <div className="header-stats">
            {stats && (
              <>
                <div className="stat-badge">
                  <Zap size={16} />
                  <span>{stats.streak} day streak</span>
                </div>
                <div className="stat-badge">
                  <Award size={16} />
                  <span>{stats.total_sessions} sessions</span>
                </div>
              </>
            )}
          </div>
        </div>
      </header>

      <div className="main-content">
        <nav className="tabs">
          <button
            className={`tab ${activeTab === 'chat' ? 'active' : ''}`}
            onClick={() => setActiveTab('chat')}
          >
            <MessageCircle size={20} />
            Ask Questions
          </button>
          <button
            className={`tab ${activeTab === 'recommendations' ? 'active' : ''}`}
            onClick={() => setActiveTab('recommendations')}
          >
            <Target size={20} />
            Recommendations
          </button>
          <button
            className={`tab ${activeTab === 'progress' ? 'active' : ''}`}
            onClick={() => setActiveTab('progress')}
          >
            <TrendingUp size={20} />
            Progress
          </button>
        </nav>

        <div className="content-area">
          {activeTab === 'chat' && (
            <div className="chat-container">
              <div className="chat-sidebar">
                <h3>Available Topics</h3>
                <div className="topics-list">
                  {topics.map((topic, idx) => (
                    <div key={idx} className="topic-card">
                      <BookOpen size={16} />
                      <div>
                        <div className="topic-name">{topic.category}</div>
                        <div className="topic-sub">{topic.subcategory}</div>
                        <div className="topic-count">{topic.question_count} questions</div>
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              <div className="chat-main">
                <div className="chat-messages">
                  {chatHistory.length === 0 ? (
                    <div className="empty-state">
                      <Brain size={64} className="empty-icon" />
                      <h2>Ask me anything!</h2>
                      <p>I can help you with mathematics, science, programming, history, and more.</p>
                      <div className="example-questions">
                        <button onClick={() => setQuestion("What is a derivative?")}>
                          What is a derivative?
                        </button>
                        <button onClick={() => setQuestion("Explain Newton's first law")}>
                          Explain Newton's first law
                        </button>
                        <button onClick={() => setQuestion("What is Python?")}>
                          What is Python?
                        </button>
                      </div>
                    </div>
                  ) : (
                    chatHistory.map((message, idx) => (
                      <div key={idx} className={`message ${message.type}`}>
                        <div className="message-content">
                          <p>{message.text}</p>
                          {message.confidence !== undefined && (
                            <div className="message-meta">
                              <span className="confidence">
                                Confidence: {(message.confidence * 100).toFixed(0)}%
                              </span>
                              {message.category && (
                                <span className="category">{message.category}</span>
                              )}
                            </div>
                          )}
                        </div>
                      </div>
                    ))
                  )}
                  {loading && (
                    <div className="message bot">
                      <div className="message-content loading">
                        <div className="typing-indicator">
                          <span></span>
                          <span></span>
                          <span></span>
                        </div>
                      </div>
                    </div>
                  )}
                </div>

                <form onSubmit={handleAskQuestion} className="chat-input-form">
                  <input
                    type="text"
                    value={question}
                    onChange={(e) => setQuestion(e.target.value)}
                    placeholder="Ask any question..."
                    disabled={loading}
                  />
                  <button type="submit" disabled={loading || !question.trim()}>
                    <Send size={20} />
                  </button>
                </form>
              </div>
            </div>
          )}

          {activeTab === 'recommendations' && (
            <div className="recommendations-container">
              <div className="section-header">
                <h2>Personalized Recommendations</h2>
                <p>Based on your learning patterns and interests</p>
              </div>

              <div className="recommendations-grid">
                {recommendations.length === 0 ? (
                  <div className="empty-state">
                    <Target size={64} className="empty-icon" />
                    <h3>No recommendations yet</h3>
                    <p>Start asking questions to get personalized study recommendations!</p>
                  </div>
                ) : (
                  recommendations.map((rec, idx) => (
                    <div key={idx} className={`recommendation-card priority-${rec.priority}`}>
                      <div className="rec-header">
                        <div className="rec-type">{rec.type}</div>
                        <div className={`rec-priority ${rec.priority}`}>
                          {rec.priority}
                        </div>
                      </div>
                      <h3>{rec.topic}</h3>
                      <p>{rec.reason}</p>
                      <div className="rec-footer">
                        <div className="rec-time">
                          <Clock size={16} />
                          {rec.estimated_time} min
                        </div>
                        <button className="rec-button">Start</button>
                      </div>
                    </div>
                  ))
                )}
              </div>
            </div>
          )}

          {activeTab === 'progress' && (
            <div className="progress-container">
              <div className="section-header">
                <h2>Your Learning Progress</h2>
                <p>Track your study journey</p>
              </div>

              {stats ? (
                <div className="stats-grid">
                  <div className="stat-card">
                    <div className="stat-icon">
                      <BookOpen size={32} />
                    </div>
                    <div className="stat-content">
                      <div className="stat-value">{stats.total_sessions}</div>
                      <div className="stat-label">Study Sessions</div>
                    </div>
                  </div>

                  <div className="stat-card">
                    <div className="stat-icon">
                      <Clock size={32} />
                    </div>
                    <div className="stat-content">
                      <div className="stat-value">{formatTime(stats.total_time)}</div>
                      <div className="stat-label">Total Study Time</div>
                    </div>
                  </div>

                  <div className="stat-card">
                    <div className="stat-icon">
                      <Zap size={32} />
                    </div>
                    <div className="stat-content">
                      <div className="stat-value">{stats.streak}</div>
                      <div className="stat-label">Day Streak</div>
                    </div>
                  </div>

                  <div className="stat-card">
                    <div className="stat-icon">
                      <Award size={32} />
                    </div>
                    <div className="stat-content">
                      <div className="stat-value">{stats.average_score.toFixed(0)}%</div>
                      <div className="stat-label">Average Score</div>
                    </div>
                  </div>

                  <div className="stat-card full-width">
                    <h3>Topics Studied</h3>
                    <div className="topics-badges">
                      {stats.topics_studied.length > 0 ? (
                        stats.topics_studied.map((topic, idx) => (
                          <span key={idx} className="topic-badge">{topic}</span>
                        ))
                      ) : (
                        <p>No topics studied yet</p>
                      )}
                    </div>
                  </div>

                  {stats.recent_activity && stats.recent_activity.length > 0 && (
                    <div className="stat-card full-width">
                      <h3>Recent Activity</h3>
                      <div className="activity-list">
                        {stats.recent_activity.map((activity, idx) => (
                          <div key={idx} className="activity-item">
                            <div className="activity-topic">{activity.topic}</div>
                            <div className="activity-details">
                              <span>{formatTime(activity.duration)}</span>
                              {activity.score && <span>{activity.score.toFixed(0)}%</span>}
                            </div>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </div>
              ) : (
                <div className="empty-state">
                  <TrendingUp size={64} className="empty-icon" />
                  <h3>No progress data yet</h3>
                  <p>Start learning to see your progress!</p>
                </div>
              )}
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default App;

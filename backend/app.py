from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
from datetime import datetime, timedelta
import json
import os
from collections import defaultdict
import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import pickle

app = Flask(__name__)
CORS(app)

# Data storage
DATA_DIR = 'data'
os.makedirs(DATA_DIR, exist_ok=True)

class StudyBuddy:
    def __init__(self):
        self.users = {}
        self.knowledge_base = self.load_knowledge_base()
        self.vectorizer = TfidfVectorizer(stop_words='english')
        self.study_sessions = defaultdict(list)
        self.user_preferences = {}
        self.load_data()
        
    def load_knowledge_base(self):
        """Load comprehensive knowledge base for question answering"""
        return {
            'mathematics': {
                'algebra': [
                    {'q': 'What is a quadratic equation?', 'a': 'A quadratic equation is a polynomial equation of degree 2, typically in the form ax² + bx + c = 0, where a ≠ 0.'},
                    {'q': 'How do you solve linear equations?', 'a': 'Linear equations can be solved by isolating the variable through inverse operations: addition/subtraction, then multiplication/division.'},
                    {'q': 'What is the quadratic formula?', 'a': 'The quadratic formula is x = (-b ± √(b²-4ac)) / 2a, used to solve equations of the form ax² + bx + c = 0.'},
                ],
                'calculus': [
                    {'q': 'What is a derivative?', 'a': 'A derivative represents the rate of change of a function at a point. It measures how a function changes as its input changes.'},
                    {'q': 'What is integration?', 'a': 'Integration is the reverse process of differentiation. It finds the area under a curve or the antiderivative of a function.'},
                    {'q': 'What is the fundamental theorem of calculus?', 'a': 'The fundamental theorem connects differentiation and integration, stating that integration and differentiation are inverse operations.'},
                ]
            },
            'science': {
                'physics': [
                    {'q': 'What is Newton\'s first law?', 'a': 'Newton\'s first law (law of inertia) states that an object at rest stays at rest and an object in motion stays in motion unless acted upon by an external force.'},
                    {'q': 'What is energy?', 'a': 'Energy is the capacity to do work. It exists in various forms including kinetic, potential, thermal, electrical, and chemical energy.'},
                    {'q': 'What is the speed of light?', 'a': 'The speed of light in vacuum is approximately 299,792,458 meters per second (about 3 × 10⁸ m/s).'},
                ],
                'chemistry': [
                    {'q': 'What is an atom?', 'a': 'An atom is the smallest unit of matter that retains the properties of an element. It consists of protons, neutrons, and electrons.'},
                    {'q': 'What is a chemical bond?', 'a': 'A chemical bond is a lasting attraction between atoms that enables the formation of molecules. Types include ionic, covalent, and metallic bonds.'},
                    {'q': 'What is the periodic table?', 'a': 'The periodic table organizes chemical elements by atomic number, electron configuration, and recurring chemical properties.'},
                ]
            },
            'programming': {
                'python': [
                    {'q': 'What is Python?', 'a': 'Python is a high-level, interpreted programming language known for its simplicity and readability. It supports multiple programming paradigms.'},
                    {'q': 'What is a list in Python?', 'a': 'A list is a mutable, ordered collection of items in Python. Lists are created using square brackets and can contain elements of different types.'},
                    {'q': 'What is object-oriented programming?', 'a': 'OOP is a programming paradigm based on objects containing data (attributes) and code (methods). Key concepts include encapsulation, inheritance, and polymorphism.'},
                ],
                'algorithms': [
                    {'q': 'What is Big O notation?', 'a': 'Big O notation describes the upper bound of algorithm complexity, representing how runtime or space requirements grow as input size increases.'},
                    {'q': 'What is a binary search?', 'a': 'Binary search is an efficient algorithm for finding an item in a sorted list by repeatedly dividing the search interval in half. Time complexity: O(log n).'},
                    {'q': 'What is recursion?', 'a': 'Recursion is a programming technique where a function calls itself to solve smaller instances of the same problem until reaching a base case.'},
                ]
            },
            'history': {
                'world_history': [
                    {'q': 'When did World War II end?', 'a': 'World War II ended in 1945, with Germany surrendering in May and Japan in September after atomic bombs were dropped on Hiroshima and Nagasaki.'},
                    {'q': 'What was the Renaissance?', 'a': 'The Renaissance was a cultural movement from the 14th to 17th century, beginning in Italy, marked by renewed interest in classical learning and values.'},
                    {'q': 'Who was Alexander the Great?', 'a': 'Alexander the Great (356-323 BCE) was a Macedonian king who created one of the largest empires in ancient history, stretching from Greece to India.'},
                ]
            },
            'language': {
                'english': [
                    {'q': 'What is a metaphor?', 'a': 'A metaphor is a figure of speech that describes something by comparing it to something else without using "like" or "as".'},
                    {'q': 'What is grammar?', 'a': 'Grammar is the set of structural rules governing the composition of clauses, phrases, and words in a language.'},
                    {'q': 'What is a verb?', 'a': 'A verb is a word that expresses an action, occurrence, or state of being. It is essential to sentence structure.'},
                ]
            }
        }
    
    def load_data(self):
        """Load user data from disk"""
        try:
            if os.path.exists(f'{DATA_DIR}/users.json'):
                with open(f'{DATA_DIR}/users.json', 'r') as f:
                    self.users = json.load(f)
            if os.path.exists(f'{DATA_DIR}/sessions.json'):
                with open(f'{DATA_DIR}/sessions.json', 'r') as f:
                    self.study_sessions = defaultdict(list, json.load(f))
            if os.path.exists(f'{DATA_DIR}/preferences.json'):
                with open(f'{DATA_DIR}/preferences.json', 'r') as f:
                    self.user_preferences = json.load(f)
        except Exception as e:
            print(f"Error loading data: {e}")
    
    def save_data(self):
        """Save user data to disk"""
        try:
            with open(f'{DATA_DIR}/users.json', 'w') as f:
                json.dump(self.users, f)
            with open(f'{DATA_DIR}/sessions.json', 'w') as f:
                json.dump(dict(self.study_sessions), f)
            with open(f'{DATA_DIR}/preferences.json', 'w') as f:
                json.dump(self.user_preferences, f)
        except Exception as e:
            print(f"Error saving data: {e}")
    
    def answer_question(self, question, user_id=None):
        """ML-powered question answering using TF-IDF similarity"""
        question = question.lower().strip()
        
        # Collect all Q&A pairs
        all_qa = []
        for category in self.knowledge_base.values():
            for subcategory in category.values():
                all_qa.extend(subcategory)
        
        if not all_qa:
            return {
                'answer': 'I don\'t have enough information to answer that question yet.',
                'confidence': 0.0,
                'category': 'unknown'
            }
        
        # Extract questions and answers
        questions = [qa['q'].lower() for qa in all_qa]
        answers = [qa['a'] for qa in all_qa]
        
        # Add the user's question to vectorize
        all_questions = questions + [question]
        
        try:
            # Vectorize and find most similar question
            tfidf_matrix = self.vectorizer.fit_transform(all_questions)
            similarities = cosine_similarity(tfidf_matrix[-1:], tfidf_matrix[:-1])[0]
            
            # Get best match
            best_idx = np.argmax(similarities)
            confidence = float(similarities[best_idx])
            
            # Find category
            category = 'general'
            count = 0
            for cat_name, category_data in self.knowledge_base.items():
                for subcat_name, qa_list in category_data.items():
                    if count <= best_idx < count + len(qa_list):
                        category = f"{cat_name}/{subcat_name}"
                        break
                    count += len(qa_list)
            
            # Track user interests
            if user_id and confidence > 0.3:
                if user_id not in self.user_preferences:
                    self.user_preferences[user_id] = {'interests': defaultdict(int), 'difficulty': 'medium'}
                self.user_preferences[user_id]['interests'][category] = \
                    self.user_preferences[user_id]['interests'].get(category, 0) + 1
                self.save_data()
            
            if confidence > 0.3:
                return {
                    'answer': answers[best_idx],
                    'confidence': confidence,
                    'category': category,
                    'related_question': questions[best_idx]
                }
            else:
                return {
                    'answer': f'I\'m not entirely sure, but based on similar questions: {answers[best_idx]}',
                    'confidence': confidence,
                    'category': category,
                    'note': 'Low confidence - answer may not be accurate'
                }
        except Exception as e:
            return {
                'answer': 'I encountered an error processing your question. Please try rephrasing it.',
                'confidence': 0.0,
                'error': str(e)
            }
    
    def get_personalized_recommendations(self, user_id):
        """Generate personalized study recommendations using ML"""
        if user_id not in self.users:
            return self.get_default_recommendations()
        
        user_data = self.users[user_id]
        sessions = self.study_sessions.get(user_id, [])
        preferences = self.user_preferences.get(user_id, {'interests': {}, 'difficulty': 'medium'})
        
        recommendations = []
        
        # Analyze study patterns
        if sessions:
            recent_sessions = sessions[-10:]
            topics_studied = [s.get('topic', '') for s in recent_sessions]
            avg_duration = np.mean([s.get('duration', 0) for s in recent_sessions])
            
            # Recommend based on weak areas
            topic_performance = defaultdict(list)
            for session in recent_sessions:
                if 'topic' in session and 'score' in session:
                    topic_performance[session['topic']].append(session['score'])
            
            weak_topics = []
            for topic, scores in topic_performance.items():
                if np.mean(scores) < 70:
                    weak_topics.append((topic, np.mean(scores)))
            
            weak_topics.sort(key=lambda x: x[1])
            
            for topic, score in weak_topics[:3]:
                recommendations.append({
                    'type': 'review',
                    'topic': topic,
                    'reason': f'Your average score is {score:.1f}%. Let\'s improve this!',
                    'priority': 'high',
                    'estimated_time': int(avg_duration * 1.5)
                })
        
        # Recommend based on interests
        if preferences['interests']:
            top_interests = sorted(preferences['interests'].items(), 
                                 key=lambda x: x[1], reverse=True)[:3]
            for interest, count in top_interests:
                recommendations.append({
                    'type': 'explore',
                    'topic': interest,
                    'reason': f'You\'ve shown interest in this area ({count} questions asked)',
                    'priority': 'medium',
                    'estimated_time': 30
                })
        
        # Time-based recommendations
        if sessions:
            last_session = datetime.fromisoformat(sessions[-1]['timestamp'])
            days_since = (datetime.now() - last_session).days
            
            if days_since > 3:
                recommendations.append({
                    'type': 'reminder',
                    'topic': 'general',
                    'reason': f'It\'s been {days_since} days since your last study session',
                    'priority': 'high',
                    'estimated_time': 20
                })
        
        # Add new topics based on progression
        if not recommendations:
            recommendations = self.get_default_recommendations()
        
        return recommendations[:5]
    
    def get_default_recommendations(self):
        """Default recommendations for new users"""
        return [
            {
                'type': 'start',
                'topic': 'mathematics/algebra',
                'reason': 'Great starting point for building foundational skills',
                'priority': 'medium',
                'estimated_time': 25
            },
            {
                'type': 'start',
                'topic': 'programming/python',
                'reason': 'Learn one of the most popular programming languages',
                'priority': 'medium',
                'estimated_time': 30
            },
            {
                'type': 'start',
                'topic': 'science/physics',
                'reason': 'Understand the fundamental laws of nature',
                'priority': 'medium',
                'estimated_time': 25
            }
        ]
    
    def track_study_session(self, user_id, session_data):
        """Track study session for ML personalization"""
        session_data['timestamp'] = datetime.now().isoformat()
        self.study_sessions[user_id].append(session_data)
        self.save_data()
        
        return {
            'success': True,
            'total_sessions': len(self.study_sessions[user_id]),
            'streak': self.calculate_streak(user_id)
        }
    
    def calculate_streak(self, user_id):
        """Calculate study streak"""
        sessions = self.study_sessions.get(user_id, [])
        if not sessions:
            return 0
        
        sessions_sorted = sorted(sessions, key=lambda x: x['timestamp'], reverse=True)
        streak = 1
        current_date = datetime.fromisoformat(sessions_sorted[0]['timestamp']).date()
        
        for session in sessions_sorted[1:]:
            session_date = datetime.fromisoformat(session['timestamp']).date()
            if (current_date - session_date).days == 1:
                streak += 1
                current_date = session_date
            elif (current_date - session_date).days > 1:
                break
        
        return streak
    
    def get_user_stats(self, user_id):
        """Get comprehensive user statistics"""
        sessions = self.study_sessions.get(user_id, [])
        
        if not sessions:
            return {
                'total_sessions': 0,
                'total_time': 0,
                'streak': 0,
                'topics_studied': [],
                'average_score': 0
            }
        
        total_time = sum(s.get('duration', 0) for s in sessions)
        scores = [s.get('score', 0) for s in sessions if 'score' in s]
        topics = list(set(s.get('topic', '') for s in sessions if s.get('topic')))
        
        return {
            'total_sessions': len(sessions),
            'total_time': total_time,
            'streak': self.calculate_streak(user_id),
            'topics_studied': topics,
            'average_score': np.mean(scores) if scores else 0,
            'recent_activity': sessions[-5:]
        }

# Initialize study buddy
study_buddy = StudyBuddy()

# API Routes
@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy', 'timestamp': datetime.now().isoformat()})

@app.route('/api/user/register', methods=['POST'])
def register_user():
    data = request.json
    user_id = data.get('user_id')
    name = data.get('name', 'Student')
    
    if not user_id:
        return jsonify({'error': 'user_id required'}), 400
    
    study_buddy.users[user_id] = {
        'name': name,
        'created_at': datetime.now().isoformat(),
        'level': 1,
        'xp': 0
    }
    study_buddy.save_data()
    
    return jsonify({
        'success': True,
        'user': study_buddy.users[user_id]
    })

@app.route('/api/ask', methods=['POST'])
def ask_question():
    data = request.json
    question = data.get('question')
    user_id = data.get('user_id')
    
    if not question:
        return jsonify({'error': 'question required'}), 400
    
    answer_data = study_buddy.answer_question(question, user_id)
    return jsonify(answer_data)

@app.route('/api/recommendations/<user_id>', methods=['GET'])
def get_recommendations(user_id):
    recommendations = study_buddy.get_personalized_recommendations(user_id)
    return jsonify({'recommendations': recommendations})

@app.route('/api/session/track', methods=['POST'])
def track_session():
    data = request.json
    user_id = data.get('user_id')
    
    if not user_id:
        return jsonify({'error': 'user_id required'}), 400
    
    result = study_buddy.track_study_session(user_id, data)
    return jsonify(result)

@app.route('/api/stats/<user_id>', methods=['GET'])
def get_stats(user_id):
    stats = study_buddy.get_user_stats(user_id)
    return jsonify(stats)

@app.route('/api/topics', methods=['GET'])
def get_topics():
    topics = []
    for category, subcategories in study_buddy.knowledge_base.items():
        for subcategory, qa_list in subcategories.items():
            topics.append({
                'category': category,
                'subcategory': subcategory,
                'question_count': len(qa_list),
                'path': f"{category}/{subcategory}"
            })
    return jsonify({'topics': topics})

if __name__ == '__main__':
    print("🧠 AI Study Buddy Backend Starting...")
    print("📚 Knowledge base loaded")
    print("🚀 Server running on http://localhost:5000")
    app.run(debug=True, port=5000)

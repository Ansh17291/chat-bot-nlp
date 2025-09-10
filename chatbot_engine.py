
import json
import nltk
import numpy as np
import re
import string
import random
from datetime import datetime
from collections import defaultdict, Counter
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.naive_bayes import MultinomialNB
from sklearn.pipeline import Pipeline
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
import warnings
warnings.filterwarnings('ignore')

def download_nltk_data():
    try:
        nltk.data.find('tokenizers/punkt')
        nltk.data.find('corpora/stopwords')
        nltk.data.find('corpora/wordnet')
    except LookupError:
        print("Downloading NLTK data...")
        nltk.download('punkt', quiet=True)
        nltk.download('stopwords', quiet=True)
        nltk.download('wordnet', quiet=True)

download_nltk_data()

class SmartChatbotEngine:
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        self.vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        self.classifier = None
        
        self.load_dataset()
        
        self.conversation_history = []
        self.user_profile = defaultdict(int)
        self.current_context = None
        
        self.train_model()
        
        self.response_variations = {
            'greeting': [
                "Hello! 😊 How can I help you today?",
                "Hi there! 👋 What would you like to know?",
                "Hey! Great to see you here! 🌟 What's on your mind?",
                "Hello! I'm excited to chat with you! ✨ How can I assist?"
            ],
            'thanks': [
                "You're absolutely welcome! 😄 Happy to help!",
                "No problem at all! 🌟 That's what I'm here for!",
                "Glad I could help! 😊 Anything else you'd like to know?",
                "You're welcome! 💫 Feel free to ask me anything else!"
            ],
            'goodbye': [
                "Goodbye! 👋 Have an amazing day ahead!",
                "See you later! ✨ Take care and come back anytime!",
                "Bye! 😊 Thanks for the wonderful conversation!",
                "Farewell! 🌟 Hope to chat with you again soon!"
            ],
            'confusion': [
                "I'm not quite sure about that. 🤔 Could you rephrase?",
                "Hmm, that's interesting! 🧐 Can you tell me more?",
                "I'd love to help! 💫 Could you be more specific?",
                "That's a great question! 🌟 Can you elaborate a bit?"
            ]
        }
        
        self.conversation_starters = [
            "What would you like to learn about today?",
            "I'm here to help with any questions you have!",
            "Feel free to ask me about technology, science, health, or anything else!",
            "What topic interests you most right now?",
            "I love discussing everything from AI to lifestyle tips. What's on your mind?"
        ]
    
    def load_dataset(self):
        """Load the Q&A dataset"""
        try:
            with open('large_qa_dataset.json', 'r', encoding='utf-8') as f:
                self.dataset = json.load(f)
            print(f"Loaded {len(self.dataset)} Q&A pairs successfully! 🎉")
        except FileNotFoundError:
            print("Dataset file not found. Creating from qa_dataset.py...")
            from qa_dataset import QADatasetManager
            qa_manager = QADatasetManager()
            self.dataset = qa_manager.dataset
            with open('large_qa_dataset.json', 'w', encoding='utf-8') as f:
                json.dump(self.dataset, f, indent=2, ensure_ascii=False)
        
        self.questions = [item['question'] for item in self.dataset]
        self.answers = [item['answer'] for item in self.dataset]
        self.intents = [item.get('intent', 'general') for item in self.dataset]
        self.categories = [item.get('category', 'general') for item in self.dataset]
    
    def preprocess_text(self, text):
        """Advanced text preprocessing"""
        if not text:
            return ""
        
        text = text.lower()
        
        text = re.sub(r'[^\w\s\?\!\.]', '', text)
        
        tokens = word_tokenize(text)
        
        processed_tokens = []
        for token in tokens:
            if token.isalpha() and token not in self.stop_words and len(token) > 2:
                lemmatized = self.lemmatizer.lemmatize(token)
                processed_tokens.append(lemmatized)
        
        return ' '.join(processed_tokens)
    
    def train_model(self):
        """Train the intent classification model"""
        print("Training the AI model... 🤖")
        
        X = [self.preprocess_text(question) for question in self.questions]
        y = self.intents
        
        self.classifier = Pipeline([
            ('tfidf', TfidfVectorizer(max_features=1000, stop_words='english')),
            ('classifier', MultinomialNB(alpha=0.1))
        ])
        
        self.classifier.fit(X, y)
        print("Model training completed! 🎯")
    
    def predict_intent(self, question):
        """Predict intent with confidence score"""
        if not self.classifier:
            return None, 0.0
        
        processed_question = self.preprocess_text(question)
        if not processed_question:
            return None, 0.0
        
        try:
            predicted_intent = self.classifier.predict([processed_question])[0]
            probabilities = self.classifier.predict_proba([processed_question])[0]
            confidence = max(probabilities)
            return predicted_intent, confidence
        except:
            return None, 0.0
    
    def find_best_match_similarity(self, question):
        """Find best matching answer using cosine similarity"""
        processed_question = self.preprocess_text(question)
        processed_questions = [self.preprocess_text(q) for q in self.questions]
        
        all_texts = processed_questions + [processed_question]
        
        try:
            tfidf_matrix = self.vectorizer.fit_transform(all_texts)
            
            question_vector = tfidf_matrix[-1]
            similarities = cosine_similarity(question_vector, tfidf_matrix[:-1]).flatten()
            
            best_idx = similarities.argmax()
            best_similarity = similarities[best_idx]
            
            return best_idx, best_similarity
        except:
            return 0, 0.0
    
    def detect_emotion(self, text):
        """Simple emotion detection based on keywords"""
        text = text.lower()
        
        emotions = {
            'happy': ['happy', 'joy', 'excited', 'great', 'awesome', 'wonderful', 'amazing', 'fantastic'],
            'sad': ['sad', 'upset', 'down', 'depressed', 'terrible', 'awful', 'horrible'],
            'angry': ['angry', 'mad', 'furious', 'annoyed', 'irritated', 'frustrated'],
            'confused': ['confused', 'lost', 'don\'t understand', 'unclear', 'puzzled'],
            'curious': ['how', 'why', 'what', 'when', 'where', 'curious', 'wonder', 'interested']
        }
        
        for emotion, keywords in emotions.items():
            if any(keyword in text for keyword in keywords):
                return emotion
        
        return 'neutral'
    
    def enhance_response(self, response, emotion='neutral', intent='general'):
        """Enhance response based on emotion and context"""
        emotion_emojis = {
            'happy': ' 😊',
            'sad': ' 🤗',
            'angry': ' 😌',
            'confused': ' 🤔',
            'curious': ' 🧐',
            'neutral': ''
        }
        
        follow_ups = {
            'programming': " Would you like to know more about coding or specific programming languages?",
            'technology': " Are you interested in learning about other tech topics?",
            'health': " Do you have other health-related questions?",
            'science': " Would you like to explore more scientific concepts?",
            'business': " Are you curious about other business or career topics?"
        }
        
        enhanced = response + emotion_emojis.get(emotion, '')
        
        category = self.get_category_from_intent(intent)
        if category in follow_ups and random.random() < 0.3:  # 30% chance
            enhanced += follow_ups[category]
        
        return enhanced
    
    def get_category_from_intent(self, intent):
        """Get category based on intent"""
        for item in self.dataset:
            if item.get('intent') == intent:
                return item.get('category', 'general')
        return 'general'
    
    def update_context(self, question, answer, intent):
        """Update conversation context"""
        self.current_context = {
            'last_question': question,
            'last_answer': answer,
            'last_intent': intent,
            'timestamp': datetime.now()
        }
        
        if intent:
            self.user_profile[intent] += 1
    
    def get_contextual_response(self, question):
        """Get response considering conversation context"""
        if self.current_context:
            last_intent = self.current_context.get('last_intent')
            question_lower = question.lower()
            
            follow_up_indicators = ['more', 'tell me about', 'what about', 'also', 'and']
            if any(indicator in question_lower for indicator in follow_up_indicators):
                category = self.get_category_from_intent(last_intent)
                related_items = [item for item in self.dataset if item.get('category') == category]
                if related_items and len(related_items) > 1:
                    return random.choice(related_items)['answer']
        
        return None
    
    def generate_personalized_greeting(self):
        """Generate greeting based on user's conversation history"""
        if not self.user_profile:
            return random.choice(self.conversation_starters)
        
        most_common_intent = max(self.user_profile, key=self.user_profile.get)
        category = self.get_category_from_intent(most_common_intent)
        
        personalized_greetings = {
            'programming': "Welcome back! Ready to dive into some coding topics? 💻",
            'technology': "Hi again! Excited to explore more tech topics with you! 🚀",
            'health': "Hello! Hope you're feeling great today! Any health questions? 🌟",
            'science': "Hey there, fellow science enthusiast! What shall we explore today? 🔬",
            'business': "Welcome back! Ready to discuss business and career topics? 📈"
        }
        
        return personalized_greetings.get(category, random.choice(self.conversation_starters))
    
    def get_smart_response(self, question):
        """Main function to get intelligent response"""
        if not question.strip():
            return "I'm here to help! What would you like to know? 😊"
        
        self.conversation_history.append({
            'type': 'user',
            'message': question,
            'timestamp': datetime.now()
        })
        
        emotion = self.detect_emotion(question)
        
        question_lower = question.lower()
        if any(word in question_lower for word in ['bye', 'goodbye', 'quit', 'exit', 'see you']):
            response = random.choice(self.response_variations['goodbye'])
            return self.enhance_response(response, emotion)
        
        if any(word in question_lower for word in ['thank', 'thanks', 'thx']):
            response = random.choice(self.response_variations['thanks'])
            return self.enhance_response(response, emotion)
        
        if any(word in question_lower for word in ['hello', 'hi', 'hey', 'greetings']):
            if self.user_profile:  # Returning user
                response = self.generate_personalized_greeting()
            else:  # New user
                response = random.choice(self.response_variations['greeting'])
            return self.enhance_response(response, emotion)
        
        contextual_response = self.get_contextual_response(question)
        if contextual_response:
            intent = self.current_context.get('last_intent', 'general')
            enhanced_response = self.enhance_response(contextual_response, emotion, intent)
            self.update_context(question, enhanced_response, intent)
            return enhanced_response
        
        predicted_intent, confidence = self.predict_intent(question)
        
        if predicted_intent and confidence > 0.3:
            matching_items = [item for item in self.dataset if item.get('intent') == predicted_intent]
            if matching_items:
                selected_item = random.choice(matching_items)
                response = selected_item['answer']
                enhanced_response = self.enhance_response(response, emotion, predicted_intent)
                self.update_context(question, enhanced_response, predicted_intent)
                return enhanced_response
        
        best_idx, similarity = self.find_best_match_similarity(question)
        
        if similarity > 0.2:
            response = self.answers[best_idx]
            intent = self.intents[best_idx]
            enhanced_response = self.enhance_response(response, emotion, intent)
            self.update_context(question, enhanced_response, intent)
            return enhanced_response
        
        confusion_responses = [
            "That's a fascinating question! 🤔 While I don't have a specific answer, I'd love to learn more about what you're curious about.",
            "Interesting topic! 🧐 Could you provide a bit more context or rephrase your question?",
            "I'm always eager to help! 💫 Could you be more specific about what you'd like to know?",
            "Great question! 🌟 I might need a bit more information to give you the best answer."
        ]
        
        response = random.choice(confusion_responses)
        return self.enhance_response(response, emotion)
    
    def get_conversation_stats(self):
        """Get detailed conversation statistics"""
        stats = {
            'total_messages': len(self.conversation_history),
            'user_interests': dict(self.user_profile),
            'most_discussed_topic': max(self.user_profile, key=self.user_profile.get) if self.user_profile else None,
            'conversation_length': len([msg for msg in self.conversation_history if msg['type'] == 'user']),
            'dataset_size': len(self.dataset),
            'available_categories': list(set(self.categories))
        }
        
        if self.conversation_history:
            start_time = self.conversation_history[0]['timestamp']
            end_time = self.conversation_history[-1]['timestamp']
            stats['duration'] = str(end_time - start_time)
        
        return stats
    
    def get_random_suggestions(self, count=3):
        """Get random question suggestions for the user"""
        categories = ['programming', 'technology', 'health', 'science', 'business']
        suggestions = []
        
        for category in random.sample(categories, min(count, len(categories))):
            category_items = [item for item in self.dataset if item.get('category') == category]
            if category_items:
                suggestions.append(random.choice(category_items)['question'])
        
        return suggestions
    
    def search_topics(self, query):
        """Search for topics related to query"""
        query = query.lower()
        results = []
        
        for item in self.dataset:
            if (query in item['question'].lower() or 
                query in item['answer'].lower() or 
                query in item.get('category', '').lower()):
                results.append(item)
        
        return results[:10]  # Return top 10 results
    
    def get_category_stats(self):
        """Get statistics by category"""
        category_counts = Counter(self.categories)
        return dict(category_counts)

# Test the engine
if __name__ == "__main__":
    print("Initializing Smart Chatbot Engine... 🚀")
    chatbot = SmartChatbotEngine()
    
    print("\n" + "="*50)
    print("🤖 SMART CHATBOT ENGINE READY!")
    print("="*50)
    
    # Test conversations
    test_questions = [
        "Hello!",
        "What is Python?",
        "How can I stay healthy?",
        "Tell me about AI",
        "Thanks for your help!"
    ]
    
    print("\nTest Conversation:")
    for question in test_questions:
        response = chatbot.get_smart_response(question)
        print(f"👤 User: {question}")
        print(f"🤖 Bot: {response}\n")
    
    stats = chatbot.get_conversation_stats()
    print("📊 Conversation Statistics:")
    for key, value in stats.items():
        print(f"   {key}: {value}")
    
    print(f"\n💡 Suggestions for you: {chatbot.get_random_suggestions()}")
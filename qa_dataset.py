# qa_dataset.py - Large Question & Answer Dataset

import json
import random

class QADatasetManager:
    def __init__(self):
        self.dataset = self.create_large_dataset()
    
    def create_large_dataset(self):
        """Create a comprehensive Q&A dataset covering various topics"""
        
        dataset = [
            # GREETINGS & SOCIAL
            {"question": "Hello", "answer": "Hello! I'm excited to chat with you today. How can I help?", "intent": "greeting", "category": "social"},
            {"question": "Hi there", "answer": "Hi! Welcome! I'm here to answer your questions and have a great conversation.", "intent": "greeting", "category": "social"},
            {"question": "Good morning", "answer": "Good morning! I hope you're having a wonderful start to your day. What's on your mind?", "intent": "greeting", "category": "social"},
            {"question": "Hey", "answer": "Hey! Great to see you here. What would you like to explore today?", "intent": "greeting", "category": "social"},
            {"question": "How are you", "answer": "I'm doing fantastic, thank you for asking! I'm always eager to help and learn. How are you doing?", "intent": "greeting", "category": "social"},
            {"question": "What's up", "answer": "Not much, just here ready to help you with whatever you need! What brings you here today?", "intent": "greeting", "category": "social"},
            {"question": "Goodbye", "answer": "Goodbye! It was wonderful chatting with you. Have an amazing day ahead!", "intent": "goodbye", "category": "social"},
            {"question": "Bye", "answer": "Bye! Thanks for the great conversation. Feel free to come back anytime!", "intent": "goodbye", "category": "social"},
            {"question": "See you later", "answer": "See you later! Take care and I look forward to our next chat!", "intent": "goodbye", "category": "social"},
            {"question": "Thank you", "answer": "You're absolutely welcome! I'm always happy to help. Is there anything else you'd like to know?", "intent": "thanks", "category": "social"},
            {"question": "Thanks", "answer": "No problem at all! Helping you makes my day. What else can I assist with?", "intent": "thanks", "category": "social"},
            
            # PYTHON PROGRAMMING
            {"question": "What is Python?", "answer": "Python is a high-level, interpreted programming language known for its simplicity and readability. Created by Guido van Rossum in 1991, it's perfect for beginners and powerful for experts.", "intent": "python_info", "category": "programming"},
            {"question": "How to learn Python?", "answer": "Start with basics: variables, data types, and control structures. Practice on platforms like Codecademy, freeCodeCamp, or Python.org's tutorial. Build small projects to reinforce learning!", "intent": "python_learning", "category": "programming"},
            {"question": "Python vs Java", "answer": "Python is more readable and faster to develop, while Java is more verbose but offers better performance. Python excels in data science, AI, and scripting; Java dominates enterprise applications.", "intent": "python_comparison", "category": "programming"},
            {"question": "Python libraries for data science", "answer": "Essential libraries include: Pandas (data manipulation), NumPy (numerical computing), Matplotlib/Seaborn (visualization), Scikit-learn (machine learning), and Jupyter (interactive notebooks).", "intent": "python_libraries", "category": "programming"},
            {"question": "How to install Python", "answer": "Visit python.org, download the latest version for your OS. On Windows, use the installer. On Mac, use Homebrew: 'brew install python'. On Linux: 'sudo apt install python3'.", "intent": "python_installation", "category": "programming"},
            {"question": "Python for beginners", "answer": "Python is perfect for beginners! It has simple syntax, great documentation, and a supportive community. Start with variables, loops, and functions. Practice daily with small programs.", "intent": "python_beginner", "category": "programming"},
            {"question": "Python frameworks", "answer": "Popular frameworks: Django (full-stack web), Flask (lightweight web), FastAPI (modern APIs), Pandas (data analysis), TensorFlow/PyTorch (machine learning), Tkinter (GUI development).", "intent": "python_frameworks", "category": "programming"},
            
            # ARTIFICIAL INTELLIGENCE & MACHINE LEARNING
            {"question": "What is artificial intelligence?", "answer": "Artificial Intelligence (AI) is the simulation of human intelligence in machines. It includes learning, reasoning, problem-solving, perception, and language understanding.", "intent": "ai_definition", "category": "technology"},
            {"question": "What is machine learning?", "answer": "Machine Learning is a subset of AI where computers learn patterns from data without explicit programming. It includes supervised, unsupervised, and reinforcement learning approaches.", "intent": "ml_definition", "category": "technology"},
            {"question": "Deep learning vs machine learning", "answer": "Deep learning is a subset of machine learning using neural networks with multiple layers. ML uses various algorithms, while deep learning specifically mimics the human brain's structure.", "intent": "ml_comparison", "category": "technology"},
            {"question": "How to start with AI?", "answer": "Begin with Python and math basics (statistics, linear algebra). Learn ML libraries like Scikit-learn, then progress to deep learning with TensorFlow or PyTorch. Practice with datasets from Kaggle.", "intent": "ai_learning", "category": "technology"},
            {"question": "AI applications", "answer": "AI powers: virtual assistants (Siri, Alexa), recommendation systems (Netflix, Amazon), autonomous vehicles, medical diagnosis, fraud detection, and natural language processing.", "intent": "ai_applications", "category": "technology"},
            {"question": "Neural networks", "answer": "Neural networks are computing systems inspired by biological neural networks. They consist of interconnected nodes (neurons) that process information and learn patterns from data.", "intent": "neural_networks", "category": "technology"},
            
            # WEB DEVELOPMENT
            {"question": "How to create a website?", "answer": "Start with HTML for structure, CSS for styling, and JavaScript for interactivity. Use frameworks like React, Vue, or Angular for complex sites. Consider platforms like WordPress for quick setup.", "intent": "web_development", "category": "programming"},
            {"question": "Frontend vs backend", "answer": "Frontend is what users see and interact with (HTML, CSS, JavaScript). Backend handles server logic, databases, and APIs (Python, Java, Node.js). Full-stack developers do both.", "intent": "web_concepts", "category": "programming"},
            {"question": "Best web frameworks", "answer": "Popular choices: React/Vue/Angular (frontend), Django/Flask (Python backend), Express.js (Node.js), Spring (Java), Ruby on Rails, and Laravel (PHP).", "intent": "web_frameworks", "category": "programming"},
            {"question": "Responsive web design", "answer": "Responsive design ensures websites work on all devices. Use CSS media queries, flexible grids, and frameworks like Bootstrap or Tailwind CSS for mobile-first design.", "intent": "responsive_design", "category": "programming"},
            
            # DATA SCIENCE
            {"question": "What is data science?", "answer": "Data science combines statistics, programming, and domain expertise to extract insights from data. It involves data collection, cleaning, analysis, visualization, and machine learning.", "intent": "data_science", "category": "technology"},
            {"question": "Data science tools", "answer": "Essential tools: Python/R (programming), Jupyter Notebooks (development), Pandas/NumPy (data manipulation), Matplotlib/Seaborn (visualization), SQL (databases), Tableau/Power BI (business intelligence).", "intent": "data_tools", "category": "technology"},
            {"question": "How to become a data scientist?", "answer": "Learn statistics, programming (Python/R), SQL, and machine learning. Practice with real datasets, build a portfolio, and consider specializing in areas like NLP, computer vision, or business analytics.", "intent": "data_career", "category": "technology"},
            {"question": "Big data", "answer": "Big data refers to extremely large datasets that require special tools and techniques. Characterized by volume, velocity, and variety. Tools include Hadoop, Spark, and cloud platforms.", "intent": "big_data", "category": "technology"},
            
            # GENERAL TECHNOLOGY
            {"question": "What is cloud computing?", "answer": "Cloud computing delivers computing services over the internet: storage, servers, databases, networking. Major providers: AWS, Google Cloud, Microsoft Azure. Benefits: scalability, cost-effectiveness, accessibility.", "intent": "cloud_computing", "category": "technology"},
            {"question": "Cybersecurity basics", "answer": "Protect yourself with: strong unique passwords, two-factor authentication, regular updates, antivirus software, secure Wi-Fi, and being cautious with emails and downloads.", "intent": "cybersecurity", "category": "technology"},
            {"question": "Blockchain technology", "answer": "Blockchain is a decentralized, distributed ledger technology that records transactions across multiple computers. It's the foundation of cryptocurrencies but has applications beyond finance.", "intent": "blockchain", "category": "technology"},
            {"question": "Internet of Things", "answer": "IoT connects everyday objects to the internet, enabling them to send/receive data. Examples: smart homes, wearables, connected cars. It's transforming how we interact with our environment.", "intent": "iot", "category": "technology"},
            
            # SCIENCE & EDUCATION
            {"question": "How does the internet work?", "answer": "The internet is a global network of interconnected computers using standardized protocols (TCP/IP) to communicate. Data travels through routers, servers, and ISPs to reach its destination.", "intent": "internet_basics", "category": "science"},
            {"question": "What is quantum computing?", "answer": "Quantum computing uses quantum mechanical phenomena like superposition and entanglement to process information. It could solve certain problems exponentially faster than classical computers.", "intent": "quantum_computing", "category": "science"},
            {"question": "Climate change", "answer": "Climate change refers to long-term shifts in global temperatures and weather patterns. Human activities, particularly greenhouse gas emissions, are the primary cause of recent climate change.", "intent": "climate", "category": "science"},
            {"question": "Renewable energy", "answer": "Renewable energy comes from naturally replenishing sources: solar, wind, hydroelectric, geothermal, and biomass. It's crucial for reducing carbon emissions and combating climate change.", "intent": "renewable_energy", "category": "science"},
            
            # HEALTH & LIFESTYLE
            {"question": "Healthy lifestyle tips", "answer": "Key elements: balanced diet with fruits/vegetables, regular exercise (150 minutes/week), 7-9 hours sleep, stress management, staying hydrated, and avoiding smoking/excessive alcohol.", "intent": "health_tips", "category": "health"},
            {"question": "Mental health importance", "answer": "Mental health affects thinking, feeling, and behavior. It's as important as physical health. Practice self-care, maintain social connections, seek help when needed, and prioritize work-life balance.", "intent": "mental_health", "category": "health"},
            {"question": "Exercise benefits", "answer": "Regular exercise improves cardiovascular health, strengthens muscles/bones, boosts mood, enhances sleep quality, increases energy, and reduces risk of chronic diseases.", "intent": "exercise", "category": "health"},
            {"question": "Nutrition basics", "answer": "Focus on whole foods: lean proteins, complex carbohydrates, healthy fats, fruits, and vegetables. Stay hydrated, limit processed foods, and maintain portion control for optimal health.", "intent": "nutrition", "category": "health"},
            
            # BUSINESS & CAREER
            {"question": "How to start a business?", "answer": "Steps: Research your market, create a business plan, secure funding, choose a business structure, register your business, get necessary permits, set up accounting, and launch with marketing.", "intent": "business_start", "category": "business"},
            {"question": "Career development tips", "answer": "Set clear goals, continuously learn new skills, network professionally, seek mentorship, take on challenging projects, ask for feedback, and maintain a growth mindset.", "intent": "career_tips", "category": "business"},
            {"question": "Remote work benefits", "answer": "Benefits include flexible schedule, no commute, better work-life balance, increased productivity, access to global opportunities, and cost savings on transportation and work clothes.", "intent": "remote_work", "category": "business"},
            {"question": "Digital marketing", "answer": "Digital marketing includes SEO, social media marketing, email marketing, content marketing, PPC advertising, and analytics. It's essential for reaching modern consumers online.", "intent": "digital_marketing", "category": "business"},
            
            # ENTERTAINMENT & CULTURE
            {"question": "Movie recommendations", "answer": "Great films span all genres! Try classics like 'The Godfather' or 'Casablanca', modern hits like Marvel movies, thought-provoking films like 'Inception', or explore international cinema.", "intent": "entertainment", "category": "culture"},
            {"question": "Book recommendations", "answer": "Diverse reading list: Fiction ('1984', 'To Kill a Mockingbird'), Non-fiction ('Sapiens', 'Atomic Habits'), Sci-fi ('Dune'), Mystery ('Gone Girl'), or self-help books for personal growth.", "intent": "books", "category": "culture"},
            {"question": "Learning new languages", "answer": "Use apps like Duolingo, practice with native speakers, watch foreign films with subtitles, listen to music in the target language, and immerse yourself in the culture.", "intent": "language_learning", "category": "culture"},
            {"question": "Travel tips", "answer": "Research destinations, book flights early, pack light, get travel insurance, learn basic local phrases, respect local customs, stay flexible with plans, and document your journey.", "intent": "travel", "category": "culture"},
            
            # RANDOM & FUN
            {"question": "Fun facts", "answer": "Did you know? Octopuses have three hearts, bananas are berries but strawberries aren't, and honey never spoils! The human brain uses about 20% of the body's energy.", "intent": "fun_facts", "category": "entertainment"},
            {"question": "Hobbies to try", "answer": "Creative: painting, writing, music, photography. Active: hiking, dancing, gardening, sports. Intellectual: reading, chess, puzzles, learning languages. Find what brings you joy!", "intent": "hobbies", "category": "entertainment"},
            {"question": "Productivity tips", "answer": "Use time-blocking, eliminate distractions, take regular breaks (Pomodoro Technique), prioritize important tasks, maintain a clean workspace, and celebrate small wins.", "intent": "productivity", "category": "lifestyle"},
            {"question": "Stress management", "answer": "Effective techniques: deep breathing, meditation, regular exercise, adequate sleep, time in nature, talking to friends, journaling, and breaking tasks into smaller steps.", "intent": "stress_relief", "category": "health"},
            
            # IDENTITY & CAPABILITIES
            {"question": "What can you do?", "answer": "I can answer questions on various topics, help with programming, provide explanations, give advice, assist with learning, and have engaging conversations. I'm here to help however I can!", "intent": "capabilities", "category": "identity"},
            {"question": "Who created you?", "answer": "I'm an AI assistant created to be helpful, informative, and engaging. I'm designed to assist with a wide range of topics and provide accurate, useful information.", "intent": "identity", "category": "identity"},
            {"question": "Are you human?", "answer": "No, I'm an AI chatbot! I'm designed to understand and respond to your questions helpfully. While I'm not human, I aim to provide valuable assistance and engaging conversation.", "intent": "identity", "category": "identity"},
            
            # HELP & SUPPORT
            {"question": "I need help", "answer": "I'm here to help! Please tell me what specific area you need assistance with - whether it's technical questions, learning something new, or just having a conversation.", "intent": "help_request", "category": "support"},
            {"question": "How do I", "answer": "I'd be happy to help you with step-by-step instructions! Could you please specify what you're trying to accomplish? The more details you provide, the better I can assist you.", "intent": "how_to", "category": "support"},
            {"question": "I don't understand", "answer": "No worries at all! Let me try to explain it differently. Could you tell me which part is confusing? I'm here to break things down until it makes sense.", "intent": "confusion", "category": "support"},
            
            # MORE ADVANCED TOPICS
            {"question": "Space exploration", "answer": "Space exploration has given us GPS, weather forecasting, and satellite communication. Current missions include Mars rovers, the James Webb telescope, and plans for lunar bases and Mars colonization.", "intent": "space", "category": "science"},
            {"question": "Genetic engineering", "answer": "Genetic engineering modifies DNA to treat diseases, improve crops, and advance research. CRISPR technology has revolutionized the field, offering precise gene editing capabilities.", "intent": "genetics", "category": "science"},
            {"question": "Virtual reality", "answer": "VR creates immersive digital environments for gaming, education, training, and therapy. Combined with AR (augmented reality), it's transforming how we interact with digital content.", "intent": "vr", "category": "technology"},
            {"question": "Cryptocurrency", "answer": "Cryptocurrency is digital money secured by cryptography and typically decentralized. Bitcoin, Ethereum, and other cryptocurrencies offer alternatives to traditional currency systems.", "intent": "crypto", "category": "technology"},
            
            # PHILOSOPHICAL & DEEP QUESTIONS
            {"question": "Meaning of life", "answer": "The meaning of life is deeply personal and varies for everyone. Many find purpose through relationships, personal growth, helping others, creative expression, or spiritual beliefs. What gives your life meaning?", "intent": "philosophy", "category": "philosophy"},
            {"question": "What is consciousness?", "answer": "Consciousness is the state of being aware of and able to think about one's existence, sensations, thoughts, and surroundings. It remains one of the deepest mysteries in science and philosophy.", "intent": "consciousness", "category": "philosophy"},
            {"question": "Ethics in AI", "answer": "AI ethics involves ensuring fairness, transparency, privacy protection, and preventing bias in AI systems. It's crucial as AI becomes more prevalent in decision-making processes affecting human lives.", "intent": "ai_ethics", "category": "philosophy"}
        ]
        
        return dataset
    
    def get_random_questions(self, count=5):
        """Get random sample questions"""
        return random.sample(self.dataset, min(count, len(self.dataset)))
    
    def get_questions_by_category(self, category):
        """Get questions filtered by category"""
        return [item for item in self.dataset if item.get('category') == category]
    
    def get_all_categories(self):
        """Get all unique categories"""
        categories = set()
        for item in self.dataset:
            if 'category' in item:
                categories.add(item['category'])
        return sorted(list(categories))
    
    def search_questions(self, query):
        """Search questions containing specific terms"""
        query = query.lower()
        results = []
        for item in self.dataset:
            if query in item['question'].lower() or query in item['answer'].lower():
                results.append(item)
        return results
    
    def get_dataset_stats(self):
        """Get statistics about the dataset"""
        categories = {}
        intents = {}
        
        for item in self.dataset:
            category = item.get('category', 'unknown')
            intent = item.get('intent', 'unknown')
            
            categories[category] = categories.get(category, 0) + 1
            intents[intent] = intents.get(intent, 0) + 1
        
        return {
            'total_questions': len(self.dataset),
            'categories': categories,
            'intents': intents,
            'unique_categories': len(categories),
            'unique_intents': len(intents)
        }

# Create and save the dataset
if __name__ == "__main__":
    qa_manager = QADatasetManager()
    
    # Save to JSON file
    with open('large_qa_dataset.json', 'w', encoding='utf-8') as f:
        json.dump(qa_manager.dataset, f, indent=2, ensure_ascii=False)
    
    # Print statistics
    stats = qa_manager.get_dataset_stats()
    print("Dataset Statistics:")
    print(f"Total Questions: {stats['total_questions']}")
    print(f"Categories: {stats['unique_categories']}")
    print(f"Intents: {stats['unique_intents']}")
    print("\nCategories breakdown:")
    for category, count in stats['categories'].items():
        print(f"  {category}: {count} questions")
    
    print("\nDataset saved as 'large_qa_dataset.json'")
    print("Sample questions:")
    for i, item in enumerate(qa_manager.get_random_questions(3), 1):
        print(f"{i}. {item['question']} ({item['category']})")
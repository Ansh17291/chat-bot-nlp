# main.py - Main Application Launcher

"""
🤖 Smart AI Chatbot - Complete System
=====================================

A comprehensive chatbot application featuring:
- Large Q&A dataset with 80+ topics
- Advanced NLP engine with machine learning
- Beautiful modern GUI interface
- Context-aware conversations
- User profiling and personalization

Created by: Your AI Assistant
Version: 1.0
"""

import sys
import os
import subprocess
import importlib.util

def check_dependencies():
    """Check and install required dependencies"""
    required_packages = {
        'tkinter': 'tkinter (usually comes with Python)',
        'nltk': 'nltk',
        'numpy': 'numpy',
        'pandas': 'pandas', 
        'scikit-learn': 'scikit-learn',
        'threading': 'threading (built-in)',
        'json': 'json (built-in)',
        'datetime': 'datetime (built-in)',
        'collections': 'collections (built-in)',
        're': 're (built-in)',
        'string': 'string (built-in)',
        'random': 'random (built-in)',
        'warnings': 'warnings (built-in)'
    }
    
    missing_packages = []
    
    print("🔍 Checking dependencies...")
    
    for package, pip_name in required_packages.items():
        try:
            if package == 'tkinter':
                import tkinter
            elif package == 'sklearn':
                import sklearn
            else:
                __import__(package)
            print(f"✅ {package} - OK")
        except ImportError:
            print(f"❌ {package} - Missing")
            missing_packages.append(pip_name)
    
    if missing_packages:
        print(f"\n🚨 Missing packages: {', '.join(missing_packages)}")
        print("💡 Install with: pip install " + " ".join(missing_packages))
        
        install = input("\n❓ Would you like to install them automatically? (y/n): ").lower()
        if install == 'y':
            try:
                for package in missing_packages:
                    if package != 'tkinter (usually comes with Python)':
                        print(f"📦 Installing {package}...")
                        subprocess.check_call([sys.executable, "-m", "pip", "install", package])
                print("✅ All packages installed successfully!")
                return True
            except Exception as e:
                print(f"❌ Error installing packages: {e}")
                return False
        else:
            return False
    
    return True

def create_project_structure():
    """Create necessary files if they don't exist"""
    print("📁 Setting up project structure...")
    
    # Check if all required files exist
    required_files = [
        'qa_dataset.py',
        'chatbot_engine.py', 
        'chatbot_gui.py'
    ]
    
    missing_files = [f for f in required_files if not os.path.exists(f)]
    
    if missing_files:
        print(f"❌ Missing files: {', '.join(missing_files)}")
        print("💡 Please ensure all project files are in the same directory:")
        print("   - qa_dataset.py (Large Q&A Dataset)")
        print("   - chatbot_engine.py (AI Engine)")
        print("   - chatbot_gui.py (GUI Interface)")
        print("   - main.py (This launcher)")
        return False
    
    print("✅ All required files found!")
    return True

def run_chatbot():
    """Run the chatbot application"""
    try:
        print("🚀 Launching Smart AI Chatbot...")
        print("="*50)
        
        # Import and run the GUI with proper import handling
        import chatbot_gui
        chatbot_gui.main()
        
    except ImportError as e:
        print(f"❌ Import Error: {e}")
        print("💡 Make sure all project files are in the same directory")
        return False
    except Exception as e:
        print(f"❌ Error running chatbot: {e}")
        return False
    
    return True

def show_welcome():
    """Show welcome message and project info"""
    welcome_text = """
╔══════════════════════════════════════════════════════════════╗
║                   🤖 SMART AI CHATBOT v1.0                  ║
╚══════════════════════════════════════════════════════════════╝

🌟 FEATURES:
   • 80+ Q&A pairs covering multiple topics
   • Advanced NLP with machine learning
   • Beautiful modern GUI interface  
   • Context-aware conversations
   • User profiling and personalization
   • Real-time suggestions
   • Statistics and analytics

📚 TOPICS COVERED:
   • Programming (Python, Web Dev, etc.)
   • Technology (AI, Cloud, Cybersecurity)
   • Health & Lifestyle
   • Science & Research
   • Business & Career
   • Culture & Entertainment

🎯 CAPABILITIES:
   • Natural language understanding
   • Intent classification
   • Similarity-based matching
   • Emotion detection
   • Context retention
   • Personalized responses

💡 USAGE TIPS:
   • Ask questions in natural language
   • Use the suggestion buttons for ideas
   • Explore different categories
   • Have contextual conversations

═══════════════════════════════════════════════════════════════
"""
    print(welcome_text)

def main():
    """Main launcher function"""
    # Show welcome message
    show_welcome()
    
    # Check Python version
    if sys.version_info < (3, 7):
        print("❌ Python 3.7 or higher is required!")
        print(f"   Current version: {sys.version}")
        return
    
    print(f"✅ Python {sys.version.split()[0]} detected")
    
    # Check dependencies
    if not check_dependencies():
        print("\n❌ Dependencies not satisfied. Please install missing packages.")
        input("Press Enter to exit...")
        return
    
    # Check project structure
    if not create_project_structure():
        print("\n❌ Project setup incomplete. Please check file structure.")
        input("Press Enter to exit...")
        return
    
    print("\n🎉 All checks passed! Starting application...")
    print("="*50)
    
    # Run the chatbot
    try:
        if not run_chatbot():
            print("\n❌ Failed to start chatbot application.")
            input("Press Enter to exit...")
    except KeyboardInterrupt:
        print("\n\n👋 Application closed by user. Goodbye!")
    except Exception as e:
        print(f"\n❌ Unexpected error: {e}")
        input("Press Enter to exit...")

if __name__ == "__main__":
    main()
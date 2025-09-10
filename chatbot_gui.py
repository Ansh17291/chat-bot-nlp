# chatbot_gui.py - Beautiful Modern Chatbot Interface

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import threading
import time
from datetime import datetime
import json
import random
from chatbot_engine import SmartChatbotEngine
import webbrowser

class ModernChatbotGUI:
    def __init__(self, root):
        self.root = root
        self.setup_window()
        self.setup_styles()
        
        # Initialize chatbot engine and show loading screen
        self.show_loading_and_init()

    def show_loading_and_init(self):
        """Show loading screen and initialize chatbot engine"""
        loading = tk.Toplevel(self.root)
        loading.title("Loading...")
        loading.geometry("400x200")
        loading.configure(bg=self.colors['white'])
        loading.resizable(False, False)
        loading.transient(self.root)
        loading.grab_set()
        
        # Center loading window
        loading.update_idletasks()
        x = (loading.winfo_screenwidth() // 2) - (400 // 2)
        y = (loading.winfo_screenheight() // 2) - (200 // 2)
        loading.geometry(f'400x200+{x}+{y}')
        
        tk.Label(loading, 
                text="🤖 Smart AI Chatbot",
                font=('Segoe UI', 20, 'bold'),
                fg=self.colors['primary'],
                bg=self.colors['white']).pack(pady=30)
        
        tk.Label(loading, 
                text="Initializing AI Engine...",
                font=('Segoe UI', 12),
                fg=self.colors['dark'],
                bg=self.colors['white']).pack()
        
        progress = ttk.Progressbar(loading, mode='indeterminate')
        progress.pack(pady=20, padx=50, fill='x')
        progress.start()

        def finish_initialization():
            try:
                self.chatbot = SmartChatbotEngine()
                loading.destroy()
                # Now create main interface
                self.create_widgets()
                self.setup_bindings()
                self.typing_animation = False
                self.suggestion_buttons = []
                self.add_bot_message("Hello! 👋 I'm your AI assistant with knowledge on programming, technology, health, science, and much more! How can I help you today?")
                self.show_suggestions()
            except Exception as e:
                loading.destroy()
                messagebox.showerror("Error", f"Failed to initialize chatbot: {str(e)}")
                self.root.quit()

        # Run initialization in a thread, but schedule GUI updates on main thread
        def init_chatbot():
            try:
                # Simulate loading time and initialize engine
                time.sleep(2)
                self.root.after(0, finish_initialization)
            except Exception as e:
                def show_error():
                    loading.destroy()
                    messagebox.showerror("Error", f"Failed to initialize chatbot: {str(e)}")
                    self.root.quit()
                self.root.after(0, show_error)

        threading.Thread(target=init_chatbot, daemon=True).start()
    
    def setup_window(self):
        """Setup main window properties"""
        self.root.title("🤖 Smart AI Chatbot - Your Intelligent Assistant")
        self.root.geometry("1200x800")
        self.root.minsize(900, 600)
        
        # Center window
        self.center_window()
        
        # Set icon (if available)
        try:
            self.root.iconbitmap('chatbot_icon.ico')
        except:
            pass
        
        # Configure grid weights
        self.root.grid_rowconfigure(0, weight=1)
        self.root.grid_columnconfigure(0, weight=1)
    
    def center_window(self):
        """Center the window on screen"""
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - (1200 // 2)
        y = (self.root.winfo_screenheight() // 2) - (800 // 2)
        self.root.geometry(f'1200x800+{x}+{y}')
    
    def setup_styles(self):
        """Setup modern styling"""
        self.colors = {
            'primary': '#2C3E50',      # Dark blue-gray
            'secondary': '#3498DB',    # Bright blue
            'success': '#27AE60',      # Green
            'warning': '#F39C12',      # Orange
            'danger': '#E74C3C',       # Red
            'light': '#ECF0F1',        # Light gray
            'dark': '#34495E',         # Dark gray
            'white': '#FFFFFF',
            'user_bubble': '#3498DB',  # Blue for user messages
            'bot_bubble': '#95A5A6',   # Gray for bot messages
            'background': '#F8F9FA'    # Very light gray background
        }
        
        # Configure ttk styles
        self.style = ttk.Style()
        self.style.theme_use('clam')
        
        # Custom styles
        self.style.configure('Title.TLabel', 
                           font=('Segoe UI', 24, 'bold'),
                           foreground=self.colors['primary'])
        
        self.style.configure('Subtitle.TLabel',
                           font=('Segoe UI', 12),
                           foreground=self.colors['dark'])
        
        self.style.configure('Modern.TButton',
                           font=('Segoe UI', 10, 'bold'),
                           padding=(20, 10))
        
        self.style.configure('Suggestion.TButton',
                           font=('Segoe UI', 9),
                           padding=(15, 8))
    
    def create_widgets(self):
        """Create main interface widgets"""
        # Main container
        main_frame = tk.Frame(self.root, bg=self.colors['background'])
        main_frame.grid(row=0, column=0, sticky='nsew', padx=10, pady=10)
        main_frame.grid_rowconfigure(1, weight=1)
        main_frame.grid_columnconfigure(1, weight=1)
        
        # Header
        self.create_header(main_frame)
        
        # Chat area
        self.create_chat_area(main_frame)
        
        # Sidebar
        self.create_sidebar(main_frame)
        
        # Input area
        self.create_input_area(main_frame)
        
        # Status bar
        self.create_status_bar(main_frame)
    
    def create_header(self, parent):
        """Create header with title and controls"""
        header_frame = tk.Frame(parent, bg=self.colors['primary'], height=80)
        header_frame.grid(row=0, column=0, columnspan=2, sticky='ew', pady=(0, 10))
        header_frame.grid_propagate(False)
        header_frame.grid_columnconfigure(0, weight=1)
        
        # Title
        title_frame = tk.Frame(header_frame, bg=self.colors['primary'])
        title_frame.grid(row=0, column=0, sticky='w', padx=20, pady=20)
        
        tk.Label(title_frame,
                text="🤖 Smart AI Chatbot",
                font=('Segoe UI', 22, 'bold'),
                fg=self.colors['white'],
                bg=self.colors['primary']).pack(side='left')
        
        tk.Label(title_frame,
                text="Your Intelligent Assistant",
                font=('Segoe UI', 11),
                fg=self.colors['light'],
                bg=self.colors['primary']).pack(side='left', padx=(10, 0))
        
        # Control buttons
        controls_frame = tk.Frame(header_frame, bg=self.colors['primary'])
        controls_frame.grid(row=0, column=1, sticky='e', padx=20)
        
        # Stats button
        stats_btn = tk.Button(controls_frame,
                             text="📊 Stats",
                             font=('Segoe UI', 10),
                             bg=self.colors['secondary'],
                             fg=self.colors['white'],
                             border=0,
                             padx=15, pady=5,
                             cursor='hand2',
                             command=self.show_stats)
        stats_btn.pack(side='right', padx=(10, 0))
        
        # Clear button
        clear_btn = tk.Button(controls_frame,
                             text="🗑️ Clear",
                             font=('Segoe UI', 10),
                             bg=self.colors['warning'],
                             fg=self.colors['white'],
                             border=0,
                             padx=15, pady=5,
                             cursor='hand2',
                             command=self.clear_chat)
        clear_btn.pack(side='right')
    
    def create_chat_area(self, parent):
        """Create main chat area"""
        # Chat container
        chat_container = tk.Frame(parent, bg=self.colors['white'], relief='flat', bd=1)
        chat_container.grid(row=1, column=1, sticky='nsew', padx=(0, 10))
        chat_container.grid_rowconfigure(0, weight=1)
        chat_container.grid_columnconfigure(0, weight=1)
        
        # Scrollable chat area
        self.chat_canvas = tk.Canvas(chat_container, bg=self.colors['white'], highlightthickness=0)
        self.chat_scrollbar = ttk.Scrollbar(chat_container, orient='vertical', command=self.chat_canvas.yview)
        self.chat_frame = tk.Frame(self.chat_canvas, bg=self.colors['white'])
        
        self.chat_frame.bind('<Configure>', self.on_chat_configure)
        self.chat_canvas.configure(yscrollcommand=self.chat_scrollbar.set)
        
        self.chat_canvas.grid(row=0, column=0, sticky='nsew')
        self.chat_scrollbar.grid(row=0, column=1, sticky='ns')
        
        self.chat_window = self.chat_canvas.create_window((0, 0), window=self.chat_frame, anchor='nw')
        
        # Bind mousewheel
        self.chat_canvas.bind('<MouseWheel>', self.on_mousewheel)
        self.chat_frame.bind('<MouseWheel>', self.on_mousewheel)
    
    def create_sidebar(self, parent):
        """Create sidebar with suggestions and info"""
        sidebar_frame = tk.Frame(parent, bg=self.colors['light'], width=300)
        sidebar_frame.grid(row=1, column=0, sticky='nsew', padx=(0, 10))
        sidebar_frame.grid_propagate(False)
        sidebar_frame.grid_rowconfigure(1, weight=1)
        
        # Sidebar header
        sidebar_header = tk.Frame(sidebar_frame, bg=self.colors['secondary'], height=50)
        sidebar_header.grid(row=0, column=0, sticky='ew')
        sidebar_header.grid_propagate(False)
        
        tk.Label(sidebar_header,
                text="💡 Quick Actions",
                font=('Segoe UI', 14, 'bold'),
                fg=self.colors['white'],
                bg=self.colors['secondary']).pack(expand=True)
        
        # Scrollable sidebar content
        sidebar_canvas = tk.Canvas(sidebar_frame, bg=self.colors['light'], highlightthickness=0)
        sidebar_scrollbar = ttk.Scrollbar(sidebar_frame, orient='vertical', command=sidebar_canvas.yview)
        self.sidebar_content = tk.Frame(sidebar_canvas, bg=self.colors['light'])
        
        sidebar_canvas.configure(yscrollcommand=sidebar_scrollbar.set)
        sidebar_canvas.grid(row=1, column=0, sticky='nsew')
        sidebar_scrollbar.grid(row=1, column=1, sticky='ns')
        
        sidebar_canvas.create_window((0, 0), window=self.sidebar_content, anchor='nw')
        self.sidebar_content.bind('<Configure>', lambda e: sidebar_canvas.configure(scrollregion=sidebar_canvas.bbox('all')))
        
        # Add sidebar content
        self.create_sidebar_content()
    
    def create_sidebar_content(self):
        """Add content to sidebar"""
        # Categories section
        categories_frame = tk.LabelFrame(self.sidebar_content,
                                       text="📚 Categories",
                                       font=('Segoe UI', 11, 'bold'),
                                       bg=self.colors['light'],
                                       fg=self.colors['dark'])
        categories_frame.pack(fill='x', padx=10, pady=10)
        
        categories = [
            ("💻 Programming", "programming"),
            ("🚀 Technology", "technology"),
            ("🏥 Health", "health"),
            ("🔬 Science", "science"),
            ("💼 Business", "business"),
            ("🎭 Culture", "culture")
        ]
        
        for display_name, category in categories:
            btn = tk.Button(categories_frame,
                          text=display_name,
                          font=('Segoe UI', 10),
                          bg=self.colors['white'],
                          fg=self.colors['dark'],
                          border=1,
                          relief='flat',
                          cursor='hand2',
                          anchor='w',
                          padx=10, pady=5,
                          command=lambda c=category: self.show_category_info(c))
            btn.pack(fill='x', padx=5, pady=2)
        
        # Quick suggestions
        self.suggestions_frame = tk.LabelFrame(self.sidebar_content,
                                             text="💭 Suggestions",
                                             font=('Segoe UI', 11, 'bold'),
                                             bg=self.colors['light'],
                                             fg=self.colors['dark'])
        self.suggestions_frame.pack(fill='x', padx=10, pady=10)
        
        # Help section
        help_frame = tk.LabelFrame(self.sidebar_content,
                                 text="❓ Help",
                                 font=('Segoe UI', 11, 'bold'),
                                 bg=self.colors['light'],
                                 fg=self.colors['dark'])
        help_frame.pack(fill='x', padx=10, pady=10)
        
        help_text = tk.Text(help_frame,
                           height=4,
                           font=('Segoe UI', 9),
                           bg=self.colors['white'],
                           fg=self.colors['dark'],
                           border=0,
                           wrap='word')
        help_text.pack(fill='x', padx=5, pady=5)
        help_text.insert('1.0', 
                        "• Ask me anything about programming, AI, health, or science!\n"
                        "• Use natural language - I understand context\n"
                        "• Try the suggestion buttons for ideas\n"
                        "• Type 'help' for more commands")
        help_text.configure(state='disabled')
    
    def create_input_area(self, parent):
        """Create input area with text box and send button"""
        input_container = tk.Frame(parent, bg=self.colors['background'])
        input_container.grid(row=2, column=0, columnspan=2, sticky='ew', pady=(10, 0))
        input_container.grid_columnconfigure(0, weight=1)
        
        # Input frame
        input_frame = tk.Frame(input_container, bg=self.colors['white'], relief='solid', bd=1)
        input_frame.grid(row=0, column=0, sticky='ew', padx=(0, 10))
        input_frame.grid_columnconfigure(0, weight=1)
        
        # Text input
        self.input_text = tk.Text(input_frame,
                                height=3,
                                font=('Segoe UI', 11),
                                bg=self.colors['white'],
                                fg=self.colors['dark'],
                                border=0,
                                wrap='word',
                                padx=15, pady=10)
        self.input_text.grid(row=0, column=0, sticky='ew')
        
        # Placeholder text
        self.input_placeholder = "Type your message here... (Press Enter to send, Shift+Enter for new line)"
        self.show_placeholder()
        
        # Send button
        send_btn = tk.Button(input_container,
                           text="Send ➤",
                           font=('Segoe UI', 12, 'bold'),
                           bg=self.colors['success'],
                           fg=self.colors['white'],
                           border=0,
                           padx=25, pady=15,
                           cursor='hand2',
                           command=self.send_message)
        send_btn.grid(row=0, column=1)
    
    def create_status_bar(self, parent):
        """Create status bar"""
        self.status_bar = tk.Label(parent,
                                 text="Ready 🟢",
                                 font=('Segoe UI', 9),
                                 bg=self.colors['primary'],
                                 fg=self.colors['white'],
                                 anchor='w',
                                 padx=10, pady=5)
        self.status_bar.grid(row=3, column=0, columnspan=2, sticky='ew')
    
    def setup_bindings(self):
        """Setup event bindings"""
        # Input text bindings
        self.input_text.bind('<Return>', self.on_enter)
        self.input_text.bind('<FocusIn>', self.on_focus_in)
        self.input_text.bind('<FocusOut>', self.on_focus_out)
        self.input_text.bind('<KeyPress>', self.on_key_press)
        
        # Window bindings
        self.root.bind('<Control-Return>', lambda e: self.send_message())
        self.root.bind('<F1>', lambda e: self.show_help())
        self.root.bind('<F5>', lambda e: self.show_suggestions())
    
    def show_placeholder(self):
        """Show placeholder text in input"""
        self.input_text.delete('1.0', 'end')
        self.input_text.insert('1.0', self.input_placeholder)
        self.input_text.configure(fg=self.colors['dark'])
        self.input_text.tag_add('placeholder', '1.0', 'end')
        self.input_text.tag_config('placeholder', foreground='gray')
    
    def hide_placeholder(self):
        """Hide placeholder text"""
        if self.input_text.get('1.0', 'end-1c') == self.input_placeholder:
            self.input_text.delete('1.0', 'end')
            self.input_text.configure(fg=self.colors['dark'])
    
    def on_focus_in(self, event):
        """Handle input focus in"""
        self.hide_placeholder()
    
    def on_focus_out(self, event):
        """Handle input focus out"""
        if not self.input_text.get('1.0', 'end-1c').strip():
            self.show_placeholder()
    
    def on_key_press(self, event):
        """Handle key press in input"""
        if self.input_text.get('1.0', 'end-1c') == self.input_placeholder:
            self.hide_placeholder()
    
    def on_enter(self, event):
        """Handle Enter key press"""
        if event.state & 0x1:  # Shift+Enter
            return  # Allow new line
        else:
            self.send_message()
            return 'break'
    
    def on_chat_configure(self, event):
        """Handle chat frame configure"""
        self.chat_canvas.configure(scrollregion=self.chat_canvas.bbox('all'))
        canvas_width = self.chat_canvas.winfo_width()
        self.chat_canvas.itemconfig(self.chat_window, width=canvas_width)
    
    def on_mousewheel(self, event):
        """Handle mouse wheel scrolling"""
        self.chat_canvas.yview_scroll(int(-1*(event.delta/120)), "units")
    
    def scroll_to_bottom(self):
        """Scroll chat to bottom"""
        self.chat_canvas.update_idletasks()
        self.chat_canvas.yview_moveto(1.0)
    
    def add_message_bubble(self, message, is_user=True, timestamp=None):
        """Add a message bubble to the chat"""
        if timestamp is None:
            timestamp = datetime.now().strftime("%H:%M")
        
        # Message container
        msg_container = tk.Frame(self.chat_frame, bg=self.colors['white'])
        msg_container.pack(fill='x', padx=10, pady=5)
        
        # Message bubble frame
        bubble_frame = tk.Frame(msg_container, bg=self.colors['white'])
        
        if is_user:
            bubble_frame.pack(anchor='e', padx=(50, 0))
            bubble_color = self.colors['user_bubble']
            text_color = self.colors['white']
            prefix = "👤 You"
        else:
            bubble_frame.pack(anchor='w', padx=(0, 50))
            bubble_color = self.colors['bot_bubble']
            text_color = self.colors['white']
            prefix = "🤖 Assistant"
        
        # Header with sender and time
        header_frame = tk.Frame(bubble_frame, bg=bubble_color)
        header_frame.pack(fill='x')
        
        tk.Label(header_frame,
                text=f"{prefix} • {timestamp}",
                font=('Segoe UI', 8, 'bold'),
                bg=bubble_color,
                fg=text_color).pack(anchor='w', padx=15, pady=(8, 2))
        
        # Message text
        msg_text = tk.Text(bubble_frame,
                         font=('Segoe UI', 11),
                         bg=bubble_color,
                         fg=text_color,
                         border=0,
                         wrap='word',
                         padx=15, pady=2,  # Use single integer values
                         cursor='arrow')
        msg_text.pack(fill='both', expand=True, pady=(2, 12))  # Set complex padding here
        
        msg_text.insert('1.0', message)
        msg_text.configure(state='disabled')
        
        # Auto-resize text widget
        msg_text.update_idletasks()
        lines = int(msg_text.index('end-1c').split('.')[0])
        msg_text.configure(height=min(lines, 10))  # Max 10 lines
        
        # Scroll to bottom
        self.root.after(100, self.scroll_to_bottom)
    
    def add_bot_message(self, message):
        """Add bot message with typing animation"""
        self.set_status("🤖 Assistant is typing...")
        
        # Show typing indicator
        typing_frame = tk.Frame(self.chat_frame, bg=self.colors['white'])
        typing_frame.pack(fill='x', padx=10, pady=5)
        
        typing_bubble = tk.Frame(typing_frame, bg=self.colors['bot_bubble'])
        typing_bubble.pack(anchor='w', padx=(0, 50))
        
        typing_label = tk.Label(typing_bubble,
                              text="🤖 Assistant is typing...",
                              font=('Segoe UI', 10, 'italic'),
                              bg=self.colors['bot_bubble'],
                              fg=self.colors['white'],
                              padx=15, pady=10)
        typing_label.pack()
        
        # Simulate typing delay
        def show_message():
            typing_frame.destroy()
            self.add_message_bubble(message, is_user=False)
            self.set_status("Ready 🟢")
            self.show_suggestions()
        
        self.root.after(1500, show_message)  # 1.5 second delay
    
    def add_user_message(self, message):
        """Add user message"""
        self.add_message_bubble(message, is_user=True)
    
    def send_message(self):
        """Send user message and get bot response"""
        user_message = self.input_text.get('1.0', 'end-1c').strip()
        
        if not user_message or user_message == self.input_placeholder:
            return
        
        # Clear input
        self.input_text.delete('1.0', 'end')
        self.show_placeholder()
        
        # Add user message
        self.add_user_message(user_message)
        
        # Get bot response in background
        def get_response():
            try:
                response = self.chatbot.get_smart_response(user_message)
                self.root.after(0, lambda: self.add_bot_message(response))
            except Exception as e:
                error_msg = f"Sorry, I encountered an error: {str(e)}"
                self.root.after(0, lambda: self.add_bot_message(error_msg))
        
        threading.Thread(target=get_response, daemon=True).start()
    
    def show_suggestions(self):
        """Show suggestion buttons"""
        # Clear existing suggestions
        for widget in self.suggestions_frame.winfo_children():
            widget.destroy()
        
        try:
            suggestions = self.chatbot.get_random_suggestions(4)
            for suggestion in suggestions:
                btn = tk.Button(self.suggestions_frame,
                              text=suggestion,
                              font=('Segoe UI', 9),
                              bg=self.colors['white'],
                              fg=self.colors['dark'],
                              border=1,
                              relief='flat',
                              cursor='hand2',
                              anchor='w',
                              padx=8, pady=4,
                              wraplength=250,
                              justify='left',
                              command=lambda s=suggestion: self.use_suggestion(s))
                btn.pack(fill='x', padx=5, pady=2)
        except Exception as e:
            print(f"Error showing suggestions: {e}")
    
    def use_suggestion(self, suggestion):
        """Use a suggestion as input"""
        self.input_text.delete('1.0', 'end')
        self.input_text.insert('1.0', suggestion)
        self.input_text.configure(fg=self.colors['dark'])
        self.input_text.focus()
    
    def show_category_info(self, category):
        """Show information about a category"""
        try:
            category_items = [item for item in self.chatbot.dataset 
                            if item.get('category') == category]
            
            if category_items:
                sample_question = random.choice(category_items)['question']
                self.use_suggestion(f"Tell me about {category}")
            else:
                self.add_bot_message(f"I have information about {category}. What would you like to know?")
        except Exception as e:
            print(f"Error showing category info: {e}")
    
    def clear_chat(self):
        """Clear chat history"""
        result = messagebox.askyesno("Clear Chat", "Are you sure you want to clear the chat history?")
        if result:
            for widget in self.chat_frame.winfo_children():
                widget.destroy()
            
            # Reset chatbot conversation history
            self.chatbot.conversation_history = []
            self.chatbot.current_context = None
            
            # Add welcome message
            self.add_bot_message("Chat cleared! 🧹 How can I help you today?")
            self.show_suggestions()
    
    def show_stats(self):
        """Show conversation statistics"""
        try:
            stats = self.chatbot.get_conversation_stats()
            
            # Create stats window
            stats_window = tk.Toplevel(self.root)
            stats_window.title("📊 Conversation Statistics")
            stats_window.geometry("500x400")
            stats_window.configure(bg=self.colors['white'])
            stats_window.transient(self.root)
            
            # Center stats window
            stats_window.update_idletasks()
            x = (stats_window.winfo_screenwidth() // 2) - (500 // 2)
            y = (stats_window.winfo_screenheight() // 2) - (400 // 2)
            stats_window.geometry(f'500x400+{x}+{y}')
            
            # Header
            header_frame = tk.Frame(stats_window, bg=self.colors['primary'])
            header_frame.pack(fill='x')
            
            tk.Label(header_frame,
                    text="📊 Conversation Statistics",
                    font=('Segoe UI', 16, 'bold'),
                    fg=self.colors['white'],
                    bg=self.colors['primary']).pack(pady=15)
            
            # Stats content
            content_frame = tk.Frame(stats_window, bg=self.colors['white'])
            content_frame.pack(fill='both', expand=True, padx=20, pady=20)
            
            # General stats
            general_frame = tk.LabelFrame(content_frame,
                                        text="General Statistics",
                                        font=('Segoe UI', 12, 'bold'),
                                        bg=self.colors['white'])
            general_frame.pack(fill='x', pady=(0, 15))
            
            general_stats = [
                ("Total Messages", stats.get('total_messages', 0)),
                ("Your Messages", stats.get('conversation_length', 0)),
                ("Dataset Size", stats.get('dataset_size', 0)),
                ("Available Categories", len(stats.get('available_categories', []))),
                ("Duration", stats.get('duration', 'N/A'))
            ]
            
            for label, value in general_stats:
                row_frame = tk.Frame(general_frame, bg=self.colors['white'])
                row_frame.pack(fill='x', padx=10, pady=5)
                
                tk.Label(row_frame,
                        text=f"{label}:",
                        font=('Segoe UI', 10, 'bold'),
                        bg=self.colors['white'],
                        fg=self.colors['dark']).pack(side='left')
                
                tk.Label(row_frame,
                        text=str(value),
                        font=('Segoe UI', 10),
                        bg=self.colors['white'],
                        fg=self.colors['secondary']).pack(side='right')
            
            # Interest stats
            if stats.get('user_interests'):
                interests_frame = tk.LabelFrame(content_frame,
                                              text="Your Interests",
                                              font=('Segoe UI', 12, 'bold'),
                                              bg=self.colors['white'])
                interests_frame.pack(fill='x', pady=(0, 15))
                
                interests = stats['user_interests']
                sorted_interests = sorted(interests.items(), key=lambda x: x[1], reverse=True)[:5]
                
                for intent, count in sorted_interests:
                    row_frame = tk.Frame(interests_frame, bg=self.colors['white'])
                    row_frame.pack(fill='x', padx=10, pady=3)
                    
                    tk.Label(row_frame,
                            text=f"{intent.replace('_', ' ').title()}:",
                            font=('Segoe UI', 10),
                            bg=self.colors['white'],
                            fg=self.colors['dark']).pack(side='left')
                    
                    tk.Label(row_frame,
                            text=f"{count} questions",
                            font=('Segoe UI', 10),
                            bg=self.colors['white'],
                            fg=self.colors['success']).pack(side='right')
            
            # Close button
            tk.Button(content_frame,
                     text="Close",
                     font=('Segoe UI', 11, 'bold'),
                     bg=self.colors['secondary'],
                     fg=self.colors['white'],
                     border=0,
                     padx=20, pady=8,
                     cursor='hand2',
                     command=stats_window.destroy).pack(pady=15)
                     
        except Exception as e:
            messagebox.showerror("Error", f"Could not load statistics: {str(e)}")
    
    def show_help(self):
        """Show help dialog"""
        help_text = """
🤖 Smart AI Chatbot Help

FEATURES:
• Intelligent responses using AI and machine learning
• Support for programming, technology, health, science, and more
• Context-aware conversations
• Personalized suggestions based on your interests

HOW TO USE:
• Type your questions in natural language
• Use the suggestion buttons for ideas
• Browse categories in the sidebar
• Press Enter to send, Shift+Enter for new line

KEYBOARD SHORTCUTS:
• Ctrl+Enter: Send message
• F1: Show this help
• F5: Refresh suggestions

TIPS:
• Be specific in your questions for better responses
• The AI learns from context - ask follow-up questions
• Try different topics to explore the knowledge base
• Use the stats button to see your conversation patterns

Enjoy chatting! 🎉
        """
        
        messagebox.showinfo("Help - Smart AI Chatbot", help_text)
    
    def set_status(self, message):
        """Update status bar"""
        self.status_bar.configure(text=message)
        self.root.update_idletasks()

def main():
    """Main function to run the chatbot GUI"""
    try:
        # Create and configure root window
        root = tk.Tk()
        
        # Set modern Windows 10/11 style if available
        try:
            root.tk.call('source', 'azure.tcl')
            root.tk.call('set_theme', 'light')
        except:
            pass  # Fall back to default theme
        
        # Create and run the application
        app = ModernChatbotGUI(root)
        
        # Start the GUI event loop
        print("🚀 Starting Chatbot GUI...")
        root.mainloop()
        
    except KeyboardInterrupt:
        print("\n👋 Goodbye!")
    except Exception as e:
        print(f"❌ Error starting application: {e}")
        messagebox.showerror("Error", f"Failed to start application: {str(e)}")

if __name__ == "__main__":
    main()
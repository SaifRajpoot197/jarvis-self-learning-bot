# 🧠 Jarvis - Self-Learning CLI Chatbot

An interactive, self-learning command-line chatbot built in Python. When Jarvis encounters a question it doesn't know, it asks the user to teach it the right response and saves that knowledge permanently in a local JSON file.

## ✨ Features

* **Self-Learning Memory:** Automatically prompts you to teach it new responses for unknown questions.
* **Persistent Knowledge (`brain.json`):** Saves all learned Q&A pairs locally so Jarvis remembers them even after you restart the program.
* **Built-in Responses:** Comes pre-programmed with basic greetings and identity responses.
* **Zero External Dependencies:** Built using only Python's standard `json` module.

## 🚀 Getting Started

### Prerequisites
* Python 3.x installed on your system.

### Installation & Usage
1. Clone the repository or download the script:
   ```bash
   git clone https://github.com
   cd jarvis-self-learning-bot
   ```
2. Run the Python script:
   ```bash
   python jarvis.py
   ```
3. Chat with Jarvis or teach it new phrases. Type `bye` to exit.

## 📂 Project Structure

```text
jarvis-self-learning-bot/
│
├── jarvis.py      # Main chatbot script
├── brain.json     # Auto-generated memory file storing learned responses
└── README.md      # Project documentation
```

## 💡 Example Output

```text
You: Hello
Jarvis: Hello! How are you?
You: What is Python?
Jarvis: I don't know this. Teach me!
What should I say? Python is a popular programming language.
Jarvis: Thank you! I learned it!
You: What is Python?
Jarvis: Python is a popular programming language.
You: bye
Bye! Nice to talk with you.
```

## 👤 Author
* **Saif**

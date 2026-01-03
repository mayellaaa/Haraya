# HARAYA Quick Start Guide

## Setup Instructions

1. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

2. **Initialize Database**
   ```bash
   python init_db.py
   ```
   This will create `haraya.db` with initial harassment patterns.

3. **Run the Application**
   ```bash
   python app.py
   ```
   The server will start on `http://localhost:5000`

4. **Access the Web Interface**
   - Open your browser
   - Navigate to `http://localhost:5000`
   - Enter text to analyze
   - Click "Analyze" to see results

## Testing the System

Try these sample inputs:

**Safe Interaction:**
```
Hello, how are you today? I hope you're having a good day.
```

**Suspicious/Uncomfortable:**
```
I feel uncomfortable about what happened earlier.
```

**Harassment (Physical):**
```
He tried to hawakan me without my consent.
```

**Harassment (Verbal):**
```
He kept making unwanted comments about my appearance and told me to stop it.
```

## Project Structure

```
HARAYA/
├── app.py                 # Flask application (main entry point)
├── database.py            # Database models and management
├── dfa_engine.py          # DFA pattern matching engine
├── preprocessing.py       # Text preprocessing
├── response_generator.py  # Classification and recommendations
├── init_db.py            # Database initialization
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── templates/
│   └── index.html        # Web interface
└── static/
    ├── style.css         # Styling
    └── script.js         # Frontend JavaScript
```

## How It Works

1. **Input**: User enters text via web interface
2. **Preprocessing**: Text is normalized, tokenized, and slang is mapped
3. **DFA Processing**: Tokens are processed through the deterministic finite automaton
4. **Classification**: Results are classified as Safe, Suspicious, or Harassment
5. **Recommendations**: Appropriate actions are suggested based on classification

## Adding New Patterns

To add new harassment patterns, you can modify `init_db.py` or interact with the database directly using the `DatabaseManager` class.

Example:
```python
db = DatabaseManager()
db.add_pattern(
    pattern='new pattern',
    pattern_type='phrase',
    severity='medium',
    category='verbal',
    description='Description of the pattern'
)
```



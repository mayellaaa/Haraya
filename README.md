# HARAYA: A DFA-Based Women Harassment Pattern Detection and Response System

HARAYA is a system designed to detect harassment patterns using Deterministic Finite Automata (DFA) and provide appropriate response recommendations to support women's safety and empowerment.

## Features

- **Pattern Detection**: Uses DFA to classify interactions as safe, potentially harmful, or harassing
- **Real-time Analysis**: Provides instant classification and recommendations
- **User-friendly Interface**: Clean, intuitive web interface for input and results
- **Pattern Database**: Maintainable lexicon of harassment patterns
- **Text Preprocessing**: Handles variations, slang, and abbreviations

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Installation & Setup

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/HARAYA.git
cd HARAYA
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

**Note for Windows users:** If `pip` is not recognized, try using `python -m pip install -r requirements.txt` or `py -m pip install -r requirements.txt`

### Step 3: Initialize the Database
```bash
python init_db.py
```

This will create the `haraya.db` database file with default harassment patterns.

### Step 4: Run the Application
```bash
python app.py
```

You should see output similar to:
```
 * Running on http://127.0.0.1:5000
```

### Step 5: Access the Application
Open your web browser and navigate to:
```
http://localhost:5000
```

## Project Structure

- `app.py` - Flask application and API endpoints
- `dfa_engine.py` - DFA-based pattern matching engine
- `preprocessing.py` - Text preprocessing and normalization
- `database.py` - Database models and lexicon management
- `response_generator.py` - Response classification and recommendations
- `init_db.py` - Database initialization script
- `templates/` - HTML templates
- `static/` - CSS and JavaScript files

## Usage

1. Enter text in the input field (conversation, messages, or situation description)
2. Click "Analyze" to process the input
3. View the classification result (Safe, Suspicious, or Harassment)
4. Review recommended actions and response suggestions

## System Architecture

The system follows a layered architecture:

1. **Input Layer**: Web interface for user input
2. **Preprocessing Layer**: Text normalization and tokenization
3. **Lexicon & Database Layer**: Pattern storage and management
4. **DFA Engine**: Pattern matching using deterministic finite automata
5. **Response Layer**: Classification and recommendation generation

## Troubleshooting

### Port Already in Use
If port 5000 is already in use, you can modify `app.py` to use a different port:
```python
if __name__ == '__main__':
    app.run(debug=True, port=5001)  # Change port number
```

### Module Not Found Errors
Make sure all dependencies are installed:
```bash
pip install --upgrade -r requirements.txt
```

### Database Errors
If you encounter database-related errors, try deleting `haraya.db` and reinitializing:
```bash
rm haraya.db  # On Windows: del haraya.db
python init_db.py
```

## Notes

- The system analyzes text-based inputs only
- Patterns are stored in a SQLite database and can be expanded
- The DFA uses a trie-like structure for efficient pattern matching
- The database file (`haraya.db`) is created automatically on first run

## License

This project is open source and available for educational purposes.

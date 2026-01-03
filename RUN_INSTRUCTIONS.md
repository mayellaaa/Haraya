# How to Run HARAYA Emergency Harassment Detection App

## Quick Start (3 Steps)

### Step 1: Install Dependencies
Open PowerShell or Command Prompt in the HARAYA folder and run:
```bash
pip install -r requirements.txt
```

### Step 2: Initialize Database (First Time Only)
```bash
python init_db.py
```
This creates the database with harassment patterns.

### Step 3: Start the Server
```bash
python app.py
```

You should see output like:
```
 * Running on http://127.0.0.1:5000
 * Debug mode: on
```

### Step 4: Open in Browser
Open your web browser and go to:
```
http://localhost:5000
```

## Detailed Instructions

### Prerequisites
- Python 3.7 or higher installed
- pip (Python package manager)

### Full Setup Process

1. **Navigate to the HARAYA folder**
   ```bash
   cd "C:\Users\Mariella Sanchez\HARAYA"
   ```

2. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```
   This installs:
   - Flask (web framework)
   - SQLAlchemy (database)
   - Flask-CORS (cross-origin support)

3. **Initialize the database** (only needed once, or if database is deleted)
   ```bash
   python init_db.py
   ```
   Expected output:
   ```
   Initializing HARAYA database...
   Database initialized with 12 patterns.
   HARAYA system ready!
   ```

4. **Run the application**
   ```bash
   python app.py
   ```
   The server will start and you'll see:
   ```
    * Serving Flask app 'app'
    * Debug mode: on
   WARNING: This is a development server...
    * Running on http://127.0.0.1:5000
   Press CTRL+C to quit
   ```

5. **Access the app**
   - Open your web browser (Chrome, Firefox, Edge, etc.)
   - Go to: `http://localhost:5000` or `http://127.0.0.1:5000`
   - You should see the HARAYA emergency harassment detection interface

### Stopping the Server
Press `Ctrl+C` in the terminal where the server is running.

### Troubleshooting

**Port 5000 already in use:**
- Change the port in `app.py` (last line): `app.run(debug=True, port=5001)`
- Then access at `http://localhost:5001`

**Database errors:**
- Delete `haraya.db` and run `python init_db.py` again

**Module not found errors:**
- Make sure you're in the HARAYA directory
- Re-run `pip install -r requirements.txt`

**Server won't start:**
- Check that Python is in your PATH
- Try: `python --version` to verify Python is installed
- Make sure no other program is using port 5000

## Using the App

1. **Enter Text**: Type or paste text into the input box (conversation, messages, situation description)
2. **Click "ANALYZE NOW"**: The DFA engine will process the text
3. **View Results**: 
   - Classification (Safe/Suspicious/Harassment)
   - Detected patterns with severity
   - Immediate action recommendations
   - Emergency contacts

## Features Available

- **Emergency Help Button**: Quick access to 911
- **Share Location**: Share your GPS location
- **Get Help**: Access support resources
- **Pattern Detection**: DFA-based harassment pattern recognition
- **Emergency Contacts**: Clickable phone numbers for help services

## Development Mode

The app runs in debug mode by default, which means:
- Changes to code will automatically reload the server
- Detailed error messages are shown
- Not suitable for production use

To run without debug mode, edit `app.py` last line:
```python
app.run(debug=False, port=5000)
```



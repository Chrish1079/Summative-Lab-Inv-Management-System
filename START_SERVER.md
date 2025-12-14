# How to Start the Flask Server

## Quick Start

1. **Open a terminal/command prompt**

2. **Navigate to the project directory:**
   ```bash
   cd "C:\Users\chris\OneDrive\Desktop\Coursework\Month 3\Summative-Lab-Inv-Management-System"
   ```

3. **Start the Flask server:**
   ```bash
   python app.py
   ```

4. **You should see:**
   ```
    * Running on http://0.0.0.0:5000
    * Debug mode: on
   ```

5. **Keep this terminal window open** - the server runs in this window

6. **Test in browser:**
   - Open: `http://localhost:5000/inventory`
   - Or: `http://127.0.0.1:5000/inventory`

## Troubleshooting

### Port 5000 Already in Use

If you get an error about port 5000 being in use:

**Option 1: Find and kill the process**
```bash
# Windows PowerShell
netstat -ano | findstr :5000
# Note the PID, then:
taskkill /PID <PID> /F
```

**Option 2: Change the port in app.py**
```python
# Change line 242 from:
app.run(debug=True, host='0.0.0.0', port=5000)
# To:
app.run(debug=True, host='0.0.0.0', port=5001)
```

### Server Won't Start

1. **Check Python is installed:**
   ```bash
   python --version
   ```

2. **Check Flask is installed:**
   ```bash
   python -c "import flask; print(flask.__version__)"
   ```

3. **Reinstall dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Connection Refused in Browser

- Make sure the server is running (check the terminal)
- Try `http://127.0.0.1:5000/inventory` instead of `localhost:5000`
- Check Windows Firewall isn't blocking port 5000
- Make sure you're using `http://` not `https://`

## Testing the Server

Once the server is running, test it:

**In browser:**
- `http://localhost:5000/inventory` - Should show `[]` (empty array)

**With CLI:**
```bash
# In a NEW terminal window
python cli.py list
```

**With curl:**
```bash
curl http://localhost:5000/inventory
```

## Running in Background (Windows)

If you want to run the server in the background on Windows:

1. **Create a batch file** `start_server.bat`:
   ```batch
   @echo off
   cd /d "%~dp0"
   python app.py
   pause
   ```

2. **Double-click** `start_server.bat` to start the server

3. **To stop:** Close the window or press Ctrl+C


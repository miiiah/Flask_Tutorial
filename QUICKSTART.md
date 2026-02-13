# Quick Start Guide

## Get Started in 3 Steps!

### Step 1: Ensure Flask is Installed
```bash
python -m pip install flask
```

### Step 2: Start the Server
```bash
python app.py
```

You should see:
```
Flask Learning Platform is starting...
Visit http://localhost:5000 to start learning!
Debug mode is enabled - changes will auto-reload
 * Running on http://127.0.0.1:5000
```

### Step 3: Open Your Browser
Navigate to: **http://localhost:5000**

## Try These Examples

### 1. View the Main Learning Page
```
http://localhost:5000
```

### 2. Test Dynamic Routing
```
http://localhost:5000/hello/John
http://localhost:5000/hello/YourName
```

### 3. Test the API Endpoints

#### Get all tasks:
```bash
curl http://localhost:5000/api/tasks
```

#### Get a specific task:
```bash
curl http://localhost:5000/api/tasks/1
```

#### Create a new task:
```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d "{\"title\": \"My New Task\", \"done\": false}"
```

#### Update a task:
```bash
curl -X PUT http://localhost:5000/api/tasks/1 \
  -H "Content-Type: application/json" \
  -d "{\"title\": \"Updated Task\", \"done\": true}"
```

### 4. Run the Test Suite
```bash
python test_api.py
```

## What to Explore

1. **Read the code** in `app.py` to see how Flask works
2. **Modify routes** and see changes instantly (debug mode auto-reloads)
3. **Add new endpoints** to practice
4. **Check the templates** in `templates/` folder
5. **Explore static files** in `static/` folder

## Troubleshooting

### Port Already in Use?
If port 5000 is busy, change it in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=8000)  # Use port 8000 instead
```

### Flask Not Found?
Install it:
```bash
python -m pip install flask
```

### Can't Access from Browser?
Make sure the server is running and check:
- http://localhost:5000
- http://127.0.0.1:5000

## Stop the Server
Press `Ctrl+C` in the terminal

---

**Happy Learning!** 🚀

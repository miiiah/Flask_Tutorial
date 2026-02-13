# Flask Learning Platform

A beautiful, interactive web application for learning Flask - Python's lightweight web framework.

## 🚀 Features

- **Interactive Learning Interface**: Modern, responsive design with smooth animations
- **REST API Examples**: Complete CRUD operations for task management
- **Dynamic Routing**: URL parameters and template rendering
- **Code Examples**: Syntax-highlighted code snippets with copy functionality
- **Real-time API Testing**: Test Flask endpoints directly from the browser

## 📋 Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

## 🛠️ Installation

1. **Clone or download this repository**

2. **Install Flask and dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

   Or install Flask directly:
   ```bash
   pip install flask
   ```

## 🎯 Running the Application

1. **Start the Flask development server**:
   ```bash
   python app.py
   ```

2. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

3. **Explore the learning platform** and try out the examples!

## 📁 Project Structure

```
flask-learning/
│
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
│
├── templates/            # HTML templates
│   ├── index.html       # Main learning page
│   └── hello.html       # Dynamic route example
│
└── static/              # Static files
    ├── css/
    │   └── styles.css   # Stylesheet
    └── js/
        └── script.js    # JavaScript functionality
```

## 🔌 API Endpoints

The application includes a fully functional REST API for task management:

### Get all tasks
```
GET /api/tasks
```

### Get a specific task
```
GET /api/tasks/<task_id>
```

### Create a new task
```
POST /api/tasks
Content-Type: application/json

{
  "title": "New Task",
  "done": false
}
```

### Update a task
```
PUT /api/tasks/<task_id>
Content-Type: application/json

{
  "title": "Updated Task",
  "done": true
}
```

### Delete a task
```
DELETE /api/tasks/<task_id>
```

### Get app information
```
GET /api/info
```

## 🧪 Testing the API

You can test the API using:

1. **Browser**: Navigate to `http://localhost:5000/api/tasks`
2. **curl**:
   ```bash
   curl http://localhost:5000/api/tasks
   ```
3. **Postman** or any API testing tool
4. **Python requests**:
   ```python
   import requests
   response = requests.get('http://localhost:5000/api/tasks')
   print(response.json())
   ```

## 🎨 Features Demonstrated

- ✅ Flask application setup and configuration
- ✅ Routing (static and dynamic)
- ✅ Template rendering with Jinja2
- ✅ Static file serving (CSS, JavaScript)
- ✅ RESTful API design
- ✅ JSON responses
- ✅ HTTP methods (GET, POST, PUT, DELETE)
- ✅ Error handling (404, 500)
- ✅ Request data handling
- ✅ URL parameters

## 📚 Learning Path

1. **Start with the basics**: Read through the introduction section
2. **Follow the setup guide**: Understand how Flask applications are structured
3. **Explore routing**: Learn about URL patterns and dynamic routes
4. **Try the examples**: Use the interactive code examples
5. **Test the API**: Make requests to the REST API endpoints
6. **Modify and experiment**: Change the code and see what happens!

## 🔧 Development Mode

The application runs in debug mode by default, which provides:
- Automatic code reloading when files change
- Detailed error messages
- Interactive debugger

**⚠️ Warning**: Never use debug mode in production!

## 🌟 Next Steps

After mastering the basics, explore:
- Database integration (SQLAlchemy)
- User authentication (Flask-Login)
- Form handling (Flask-WTF)
- Blueprints for larger applications
- Deployment (Heroku, AWS, etc.)

## 📖 Resources

- [Official Flask Documentation](https://flask.palletsprojects.com/)
- [Flask Mega-Tutorial](https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-i-hello-world)
- [Flask GitHub Repository](https://github.com/pallets/flask)

## 🤝 Contributing

Feel free to modify and extend this learning platform! Add new examples, improve the UI, or create additional API endpoints.

## 📝 License

This project is open source and available for educational purposes.

---

**Happy Learning! 🎉**

Built with ❤️ for Flask learners

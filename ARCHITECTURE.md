# Flask Learning Platform - Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                    CLIENT LAYER (Browser)                        │
│                                                                  │
│  User Interface: http://localhost:5000                          │
│  • Beautiful Learning Page with Interactive Examples            │
│  • Dynamic Routes: /hello/<name>                                │
│  • API Testing Interface                                        │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         │ HTTP Requests (GET, POST, PUT, DELETE)
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                   FLASK APPLICATION LAYER                        │
│                         (app.py)                                 │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    ROUTING LAYER                          │  │
│  │                                                            │  │
│  │  Web Routes:                                              │  │
│  │  • GET  /              → index()                          │  │
│  │  • GET  /hello/<name>  → hello(name)                      │  │
│  │                                                            │  │
│  │  API Routes:                                              │  │
│  │  • GET    /api/tasks           → get_tasks()              │  │
│  │  • GET    /api/tasks/<id>      → get_task(id)             │  │
│  │  • POST   /api/tasks           → create_task()            │  │
│  │  • PUT    /api/tasks/<id>      → update_task(id)          │  │
│  │  • DELETE /api/tasks/<id>      → delete_task(id)          │  │
│  │  • GET    /api/info            → app_info()               │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                  TEMPLATE ENGINE                          │  │
│  │                     (Jinja2)                              │  │
│  │                                                            │  │
│  │  • render_template('index.html')                          │  │
│  │  • render_template('hello.html', name=name)               │  │
│  │  • url_for('static', filename='...')                      │  │
│  └──────────────────────────────────────────────────────────┘  │
│                                                                  │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                  ERROR HANDLERS                           │  │
│  │                                                            │  │
│  │  • 404 Not Found       → JSON error response              │  │
│  │  • 500 Internal Error  → JSON error response              │  │
│  └──────────────────────────────────────────────────────────┘  │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         │ Data Access
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│                      DATA LAYER                                  │
│                   (In-Memory Storage)                            │
│                                                                  │
│  tasks = [                                                       │
│    {'id': 1, 'title': 'Learn Flask Basics', 'done': True},     │
│    {'id': 2, 'title': 'Build a REST API', 'done': False},      │
│    {'id': 3, 'title': 'Deploy Flask App', 'done': False}       │
│  ]                                                               │
└─────────────────────────────────────────────────────────────────┘


┌─────────────────────────────────────────────────────────────────┐
│                    STATIC FILES LAYER                            │
│                                                                  │
│  static/                                                         │
│  ├── css/                                                        │
│  │   └── styles.css      (11KB - Beautiful modern styling)     │
│  └── js/                                                         │
│      └── script.js        (5KB - Interactive features)          │
│                                                                  │
│  templates/                                                      │
│  ├── index.html           (19KB - Main learning page)           │
│  └── hello.html           (Dynamic route example)               │
└─────────────────────────────────────────────────────────────────┘


═══════════════════════════════════════════════════════════════════
                        REQUEST FLOW EXAMPLE
═══════════════════════════════════════════════════════════════════

Example 1: Loading Main Page
────────────────────────────
Browser → GET / → Flask Router → index() → render_template() 
       → Jinja2 processes index.html → Returns HTML → Browser

Example 2: API Request
────────────────────────────
Browser → GET /api/tasks → Flask Router → get_tasks() 
       → Access tasks list → jsonify() → Returns JSON → Browser

Example 3: Creating a Task
────────────────────────────
Browser → POST /api/tasks + JSON data → Flask Router → create_task()
       → Validate data → Add to tasks list → jsonify() 
       → Returns 201 Created + JSON → Browser


═══════════════════════════════════════════════════════════════════
                         TECHNOLOGY STACK
═══════════════════════════════════════════════════════════════════

Backend:
  • Flask 3.1.2          - Web framework
  • Werkzeug 3.1.5       - WSGI toolkit
  • Jinja2 3.1.6         - Template engine
  • Python 3.14          - Programming language

Frontend:
  • HTML5                - Structure
  • CSS3                 - Styling (with custom properties & animations)
  • Vanilla JavaScript   - Interactivity
  • Google Fonts         - Typography (Inter, Fira Code)

Development:
  • Debug Mode           - Auto-reload on changes
  • Error Handlers       - Custom 404/500 pages
  • Test Suite           - Comprehensive API tests


═══════════════════════════════════════════════════════════════════
                         PROJECT STRUCTURE
═══════════════════════════════════════════════════════════════════

flask-learning/
│
├── app.py                    # Main Flask application (3.5KB)
├── requirements.txt          # Python dependencies
├── README.md                # Complete documentation (4.6KB)
├── QUICKSTART.md            # Quick start guide
├── INTEGRATION_SUMMARY.md   # Integration summary (4.2KB)
├── test_api.py              # API test suite (4.4KB)
│
├── templates/               # Jinja2 templates
│   ├── index.html          # Main learning page (19KB)
│   └── hello.html          # Dynamic route example
│
└── static/                  # Static assets
    ├── css/
    │   └── styles.css      # Beautiful CSS (11.8KB)
    └── js/
        └── script.js       # Interactive JS (5.6KB)


═══════════════════════════════════════════════════════════════════
                            FEATURES
═══════════════════════════════════════════════════════════════════

✅ RESTful API with full CRUD operations
✅ Dynamic routing with URL parameters
✅ Template rendering with Jinja2
✅ Static file serving (CSS, JavaScript)
✅ JSON request/response handling
✅ Custom error handlers
✅ Debug mode for development
✅ Comprehensive test suite
✅ Beautiful, modern UI with animations
✅ Responsive design
✅ Code syntax highlighting
✅ Interactive examples
✅ Copy-to-clipboard functionality
✅ Smooth scrolling navigation
✅ Parallax effects
✅ SEO optimized

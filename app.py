from flask import Flask, render_template, jsonify, request
from datetime import datetime

app = Flask(__name__)

# Sample data for demonstration
tasks = [
    {'id': 1, 'title': 'Learn Flask Basics', 'done': True},
    {'id': 2, 'title': 'Build a REST API', 'done': False},
    {'id': 3, 'title': 'Deploy Flask App', 'done': False}
]

@app.route('/')
def index():
    """Render the main learning page"""
    return render_template('index.html')

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    """Get all tasks - REST API example"""
    return jsonify({
        'tasks': tasks,
        'count': len(tasks),
        'timestamp': datetime.now().isoformat()
    })

@app.route('/api/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """Get a specific task by ID"""
    task = next((t for t in tasks if t['id'] == task_id), None)
    if task is None:
        return jsonify({'error': 'Task not found'}), 404
    return jsonify({'task': task})

@app.route('/api/tasks', methods=['POST'])
def create_task():
    """Create a new task"""
    if not request.json or 'title' not in request.json:
        return jsonify({'error': 'Title is required'}), 400
    
    new_task = {
        'id': (tasks[-1]['id'] if tasks else 0) + 1,
        'title': request.json['title'],
        'done': request.json.get('done', False)
    }
    tasks.append(new_task)
    return jsonify({'task': new_task, 'message': 'Task created successfully'}), 201

@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """Update an existing task"""
    task = next((t for t in tasks if t['id'] == task_id), None)
    if task is None:
        return jsonify({'error': 'Task not found'}), 404
    
    if 'title' in request.json:
        task['title'] = request.json['title']
    if 'done' in request.json:
        task['done'] = request.json['done']
    
    return jsonify({'task': task, 'message': 'Task updated successfully'})

@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task"""
    global tasks
    task = next((t for t in tasks if t['id'] == task_id), None)
    if task is None:
        return jsonify({'error': 'Task not found'}), 404
    
    tasks = [t for t in tasks if t['id'] != task_id]
    return jsonify({'message': 'Task deleted successfully'})

@app.route('/hello/<name>')
def hello(name):
    """Dynamic route example"""
    return render_template('hello.html', name=name)

@app.route('/api/info')
def app_info():
    """Get application information"""
    return jsonify({
        'app_name': 'Flask Learning Platform',
        'version': '1.0.0',
        'framework': 'Flask',
        'python_version': '3.x',
        'features': [
            'REST API',
            'Dynamic Routing',
            'Template Rendering',
            'JSON Responses'
        ]
    })

@app.errorhandler(404)
def not_found(error):
    """Custom 404 error handler"""
    return jsonify({'error': 'Resource not found'}), 404

@app.errorhandler(500)
def internal_error(error):
    """Custom 500 error handler"""
    return jsonify({'error': 'Internal server error'}), 500

if __name__ == '__main__':
    print("Flask Learning Platform is starting...")
    print("Visit http://localhost:5000 to start learning!")
    print("Debug mode is enabled - changes will auto-reload")
    app.run(debug=True, host='0.0.0.0', port=5000)

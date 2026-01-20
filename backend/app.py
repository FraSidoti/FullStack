from flask import Flask, jsonify, request
from flask_cors import CORS
from db_manager import DatabaseManager

app = Flask(__name__)
# Abilita CORS per permettere ad Angular di chiamare Flask
CORS(app) 

# Istanzia la classe separata per il database 
db = DatabaseManager()

@app.route('/tasks', methods=['GET'])
def get_tasks():
    tasks = db.get_all_tasks()
    return jsonify(tasks)

@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.json
    if not data or 'title' not in data:
        return jsonify({"error": "Titolo mancante"}), 400
    db.add_task(data['title'])
    return jsonify({"message": "Task creato con successo"}), 201

@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    db.delete_task(task_id)
    return jsonify({"message": "Task eliminato"})

if __name__ == '__main__':
    app.run(debug=True)
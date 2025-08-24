from flask import Flask,jsonify,request

app = Flask(__name__)

tasks = [
    {"id": 1, "title": "Buy groceries", "done": False},
    {"id": 2, "title": "Learn Flask", "done": True}
]

next_id = 3

@app.route("/tasks",methods=["GET"])
def get_tasks():
    return jsonify(tasks),200

@app.route("/tasks",methods=["POST"])
def create_task():
    global next_id
    data = request.get_json()

    if not data or 'title' not in data:
        return jsonify({"error":"Title is required"}),400
    
    task = {
        "id":next_id,
        "title":data["title"],
        "done":data.get("done",False)
    }
    next_id +=1
    tasks.append(task)

    return jsonify(task),201

@app.route("/tasks/<int:task_id>",methods=["PUT"])
def update_task(task_id):
    data = request.get_json()
    for task in tasks:
        if task["id"] == task_id:
            task["title"] = data.get('title',task["title"])
            task["done"] = data.get('done',task["done"])
            return jsonify(task),200
    
    return jsonify({"error":"task not found"}),400

@app.route("/tasks/<int:task_id>",methods=["DELETE"])
def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return jsonify({"message":"task deleted"}),200

if __name__ == "__main__":
    app.run(debug=True)
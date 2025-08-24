from flask import Flask,jsonify,request

app = Flask(__name__)

tasks = [
    {"id": 1, "title": "Buy groceries", "done": False},
    {"id": 2, "title": "Learn Flask", "done": True}
]

next_id = 3

@app.route("/tasks",methods=["GET"])
def get_tasks():
    return success_response(data=tasks, message="Tasks retrieved", status=200)

@app.route("/tasks",methods=["POST"])
def create_task():
    global next_id
    data = request.get_json(silent=True)

    if not data :
        return error_response("Invalid JSON", 400)
    if 'tile' not in data or not data["title"].strip():
        return error_response("Title is required", 400)
    
    done_value = data.get('done')
    if done_value is not None:
        if isinstance(done_value, bool):
            task['done'] = done_value
        elif isinstance(done_value, str):
            task['done'] = done_value.lower() in ['true', '1', 'yes', 'on']
        else:
            task['done'] = bool(done_value)
    
    task = {
        "id":next_id,
        "title":data["title"],
        "done":data.get("done",False)
    }
    next_id +=1
    tasks.append(task)

    return success_response(data=task,message="task added",status=201)

@app.route("/tasks/<int:task_id>",methods=["PUT"])
def update_task(task_id):
   
    task = find_task(task_id)

    if not task:
        return error_response("Task not found", 404)
    
    data = request.get_json(silent=True)

    if not data:
        return error_response("Invalid JSON", 400)
    
    done_value = data.get('done')
    if done_value is not None:
        if isinstance(done_value, bool):
            task['done'] = done_value
        elif isinstance(done_value, str):
            task['done'] = done_value.lower() in ['true', '1', 'yes', 'on']
        else:
            task['done'] = bool(done_value)
    
    task["title"] = data.get('title',task["title"])
    task["done"] = data.get('done',task["done"])
    return success_response(data=task,message="task updated",status=200)
    
   

@app.route("/tasks/<int:task_id>",methods=["DELETE"])
def delete_task(task_id):
    global tasks
    tasks = [t for t in tasks if t["id"] != task_id]
    return success_response(data=tasks,message="task deleted",status=201)

#helper funcitons
def success_response(data=None,message="Success",status=200):
    return jsonify({"success":True,"message":message,"data":data}),status

def error_response(message="Error",status=400):
    return jsonify({"success":False,"message":message}),status
def find_task(task_id):
    return next((t for t in tasks if t["id"]==task_id),None)

#custom error handler
@app.errorhandler(404)
def not_found(error):
    return error_response("Endpoint not found",404)

@app.errorhandler(500)
def internal_error(error):
    return error_response("Server not working",500)

if __name__ == "__main__":
    app.run(debug=True)
from flask import Flask,jsonify,request

app = Flask(__name__)

notes = [
    {"id":1,"title":"day1","content":"learned flask"},
    {"id":2,"title":"day2","content":"learn docker"}
]

next_id = 3

@app.route("/notes",methods=["GET"])
def get_notes():
    return success_response(data=notes, message="Notes retrieved", status=200)

@app.route("/notes",methods=["POST"])
def create_note():
    global next_id
    data  =  request.get_json()

    if not data :
        return error_response("Invalid JSON", 400)
    if 'title' not in data or not data['title']:
        return error_response("Title is required", 400)
    if 'content' not in data:
        return error_response("Content is required", 400)
    
    note = {
        "id":next_id,
        "title":data.get('title'),
        "content":data.get('content')
    }

    notes.append(note)
    next_id +=1

    return success_response(data=note,message="note added",status=201)

@app.route("/notes/<int:note_id>",methods=["PUT"])
def update_notes(note_id):
    note = find_notes(note_id)

    if not note:
        return error_response("note not found", 404)
    
    data = request.get_json(silent=True)
    if not data:
        return error_response("Invalid JSON", 400)
    
    note["title"] = data.get("title",note["title"])
    note["content"] = data.get("content",note["content"])
    return success_response(data=note,message="note updated",status=200)


@app.route("/notes/<int:note_id>",methods=["DELETE"])
def delete_note(note_id):
     global notes
     notes = [n for n in notes if n["id"] != note_id]
     return success_response(data=notes,message="note deleted",status=201)

#helper funcitons
def success_response(data=None,message="Success",status=200):
    return jsonify({"success":True,"message":message,"data":data}),status
def error_response(message="Error",status=400):
    return jsonify({"success":False,"message":message}),status
def find_notes(note_id):
    return next((n for n in notes if n["id"]==note_id),None)

#custom error handler
@app.errorhandler(404)
def not_found(error):
    return error_response("Endpoint not found",404)

@app.errorhandler(500)
def internal_error(error):
    return error_response("Server not working",500)

if __name__ == "__main__":
    app.run(debug=True)
    
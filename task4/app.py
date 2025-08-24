from flask import Flask,jsonify,request

app = Flask(__name__)

notes = [
    {"id":1,"title":"day1","content":"learned flask"},
    {"id":2,"title":"day2","content":"learn docker"}
]

next_id = 3

@app.route("/notes",methods=["GET"])
def get_notes():
    return jsonify(notes),200

@app.route("/notes",methods=["POST"])
def create_note():
    global next_id
    data  =  request.get_json()
    if not data or 'title' not in data or 'content' not in data:
        return jsonify({"error":"fields can't be blank"})
    
    note = {
        "id":next_id,
        "title":data.get('title'),
        "content":data.get('content')
    }

    notes.append(note)
    next_id +=1

    return jsonify({"message":"note added"}),201

@app.route("/notes/<int:note_id>",methods=["PUT"])
def update_notes(note_id):
    data = request.get_json()
    for note in notes:
        if note["id"] == note_id:
            note["title"] = data.get("title",note["title"])
            note["content"] = data.get("content",note["content"])
            return jsonify(note),200
    return jsonify({"error":"task not found"})

@app.route("/notes/<int:note_id>",methods=["DELETE"])
def delete_note(note_id):
     global notes
     notes = [n for n in notes if n["id"] != note_id]
     return jsonify({"message":"data deleted"},{"data":notes}),200

if __name__ == "__main__":
    app.run(debug=True)
    
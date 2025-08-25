from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# Configure the database
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///notes.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False  # Fixed typo: tRACK -> TRACK

# Initialize the db
db = SQLAlchemy(app)


class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    content = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow, nullable=False)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "content": self.content,
            "created_at": self.created_at.isoformat(),
            "updated_at": self.updated_at.isoformat()
        }

    def __repr__(self):
        return f"<Note {self.title}>"


# Create tables
with app.app_context():
    db.create_all()
    print("Database created")


# Helper functions
def success_response(data=None, message="Success", status=200):
    return jsonify({"success": True, "message": message, "data": data}), status


def error_response(message="Error", status=400):
    return jsonify({"success": False, "message": message}), status


def convert_to_list(items):
    """Converts a list of Note objects to a list of dicts"""
    return [item.to_dict() for item in items]


# Routes
@app.route("/notes", methods=["GET"])
def get_notes():
    notes = Note.query.all()
    return success_response(data=convert_to_list(notes), message="Notes retrieved", status=200)


@app.route("/notes", methods=["POST"])
def create_note():
    data = request.get_json()

    if not data:
        return error_response("Invalid JSON", 400)

    title = data.get('title', '').strip()
    content = data.get('content', '').strip()

    if not title:
        return error_response("Title is required", 400)
    if not content:
        return error_response("Content is required", 400)

    new_note = Note(title=title, content=content)
    db.session.add(new_note)
    db.session.commit()

    return success_response(data=new_note.to_dict(), message="Note added", status=201)


@app.route("/notes/<int:note_id>", methods=["PUT"])
def update_note(note_id):
    note = Note.query.get(note_id)

    if not note:
        return error_response("Note not found", 404)

    data = request.get_json()
    if not data:
        return error_response("Invalid JSON", 400)

    title = data.get('title', '').strip()
    content = data.get('content', '').strip()

    if not title:
        return error_response("Title is required", 400)
    if not content:
        return error_response("Content is required", 400)

    note.title = title
    note.content = content
    note.updated_at = datetime.utcnow()  
    db.session.commit()

    return success_response(data=note.to_dict(), message="Note updated", status=200)


@app.route("/notes/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    note = Note.query.get(note_id)

    if not note:
        return error_response("Note not found", 404)

    db.session.delete(note)
    db.session.commit()

    return success_response(data=note.to_dict(), message="Note deleted", status=200)  # Use 200 or 204


# Custom error handlers
@app.errorhandler(404)
def not_found(error):
    return error_response("Endpoint not found", 404)

@app.errorhandler(500)
def internal_error(error):
    return error_response("Server error", 500)


if __name__ == "__main__":
    app.run(debug=True)
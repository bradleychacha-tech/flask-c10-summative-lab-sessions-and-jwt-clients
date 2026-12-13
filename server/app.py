from flask import Flask, request, jsonify, session
from extensions import db, migrate, bcrypt
from models import User, Note

app = Flask(__name__)

app.config["SECRET_KEY"] = "my-simple-secret-key-change-this-later"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///productivity.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"

db.init_app(app)
migrate.init_app(app, db)
bcrypt.init_app(app)


# Get the logged-in user
def get_current_user():
    user_id = session.get("user_id")

    if user_id is None:
        return None

    return db.session.get(User, user_id)


# Home route
@app.route("/")
def home():
    return jsonify({"message": "Productivity App API is running"})


# SIGN UP
@app.route("/signup", methods=["POST"])
def signup():
    data = request.get_json() or {}

    username = data.get("username", "").strip()
    password = data.get("password", "")
    password_confirmation = data.get("password_confirmation", "")

    if not username or not password:
        return jsonify({"errors": ["Username and password are required"]}), 400

    if password != password_confirmation:
        return jsonify({"errors": ["Passwords do not match"]}), 400

    if User.query.filter_by(username=username).first():
        return jsonify({"errors": ["Username already exists"]}), 409

    password_hash = bcrypt.generate_password_hash(password).decode("utf-8")

    user = User(
        username=username,
        password_hash=password_hash
    )

    db.session.add(user)
    db.session.commit()

    session.clear()
    session["user_id"] = user.id

    return jsonify({
        "id": user.id,
        "username": user.username
    }), 201


# LOGIN
@app.route("/login", methods=["POST"])
def login():
    data = request.get_json() or {}

    username = data.get("username", "").strip()
    password = data.get("password", "")

    user = User.query.filter_by(username=username).first()

    if user is None or not bcrypt.check_password_hash(
        user.password_hash, password
    ):
        return jsonify({"errors": ["Invalid username or password"]}), 401

    session.clear()
    session["user_id"] = user.id

    return jsonify({
        "id": user.id,
        "username": user.username
    }), 200


# CHECK SESSION
@app.route("/check_session", methods=["GET"])
def check_session():
    user = get_current_user()

    if user is None:
        return jsonify({}), 200

    return jsonify({
        "id": user.id,
        "username": user.username
    }), 200


# LOGOUT
@app.route("/logout", methods=["DELETE"])
def logout():
    session.clear()
    return jsonify({}), 200


# GET ALL NOTES WITH PAGINATION
@app.route("/notes", methods=["GET"])
def get_notes():
    user = get_current_user()

    if user is None:
        return jsonify({"error": "Please log in first"}), 401

    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 10, type=int)

    if page < 1 or per_page < 1:
        return jsonify({"error": "Page and per_page must be positive"}), 400

    if per_page > 50:
        per_page = 50

    notes = Note.query.filter_by(user_id=user.id).order_by(
        Note.id.desc()
    ).paginate(
        page=page,
        per_page=per_page,
        error_out=False
    )

    notes_list = []

    for note in notes.items:
        notes_list.append({
            "id": note.id,
            "title": note.title,
            "content": note.content,
            "created_at": note.created_at.isoformat()
        })

    return jsonify({
        "notes": notes_list,
        "page": notes.page,
        "per_page": notes.per_page,
        "total": notes.total,
        "pages": notes.pages
    }), 200


# CREATE A NOTE
@app.route("/notes", methods=["POST"])
def create_note():
    user = get_current_user()

    if user is None:
        return jsonify({"error": "Please log in first"}), 401

    data = request.get_json() or {}

    title = data.get("title", "").strip()
    content = data.get("content", "").strip()

    if not title or not content:
        return jsonify({"error": "Title and content are required"}), 400

    note = Note(
        title=title,
        content=content,
        user_id=user.id
    )

    db.session.add(note)
    db.session.commit()

    return jsonify({
        "id": note.id,
        "title": note.title,
        "content": note.content,
        "created_at": note.created_at.isoformat()
    }), 201


# GET ONE NOTE
@app.route("/notes/<int:note_id>", methods=["GET"])
def get_one_note(note_id):
    user = get_current_user()

    if user is None:
        return jsonify({"error": "Please log in first"}), 401

    note = Note.query.filter_by(
        id=note_id,
        user_id=user.id
    ).first()

    if note is None:
        return jsonify({"error": "Note not found"}), 404

    return jsonify({
        "id": note.id,
        "title": note.title,
        "content": note.content,
        "created_at": note.created_at.isoformat()
    }), 200


# UPDATE A NOTE
@app.route("/notes/<int:note_id>", methods=["PATCH"])
def update_note(note_id):
    user = get_current_user()

    if user is None:
        return jsonify({"error": "Please log in first"}), 401

    note = Note.query.filter_by(
        id=note_id,
        user_id=user.id
    ).first()

    if note is None:
        return jsonify({"error": "Note not found"}), 404

    data = request.get_json() or {}

    if "title" in data:
        title = data["title"].strip()

        if not title:
            return jsonify({"error": "Title cannot be empty"}), 400

        note.title = title

    if "content" in data:
        content = data["content"].strip()

        if not content:
            return jsonify({"error": "Content cannot be empty"}), 400

        note.content = content

    db.session.commit()

    return jsonify({
        "id": note.id,
        "title": note.title,
        "content": note.content,
        "created_at": note.created_at.isoformat()
    }), 200


# DELETE A NOTE
@app.route("/notes/<int:note_id>", methods=["DELETE"])
def delete_note(note_id):
    user = get_current_user()

    if user is None:
        return jsonify({"error": "Please log in first"}), 401

    note = Note.query.filter_by(
        id=note_id,
        user_id=user.id
    ).first()

    if note is None:
        return jsonify({"error": "Note not found"}), 404

    db.session.delete(note)
    db.session.commit()

    return jsonify({}), 200


if __name__ == "__main__":
    app.run(port=5555, debug=True)
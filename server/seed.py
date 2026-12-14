from app import app
from extensions import db, bcrypt
from models import User, Note


# Run database operations
with app.app_context():
    db.create_all()

    user = User.query.filter_by(username="bradley").first()

    if user is None:
        password_hash = bcrypt.generate_password_hash(
            "password123"
        ).decode("utf-8")

        user = User(
            username="bradley",
            password_hash=password_hash
        )

        db.session.add(user)
        db.session.commit()

    if Note.query.filter_by(user_id=user.id).count() == 0:
        note1 = Note(
            title="My first note",
            content="This is my first productivity note.",
            user_id=user.id
        )

        note2 = Note(
            title="Study Python",
            content="Practise Python and Flask every day.",
            user_id=user.id
        )

        db.session.add(note1)
        db.session.add(note2)
        db.session.commit()

    print("Database seeded successfully!")
from app import create_app
from models import db, User
from werkzeug.security import generate_password_hash

app = create_app()

def create_admin(email, password):
    with app.app_context():
        if User.query.filter_by(email=email).first():
            print(f"User with email {email} already exists.")
            return

        admin = User(
            email=email,
            phone_number="0000000000", # Dummy phone for admin
            password_hash=generate_password_hash(password),
            role='admin'
        )
        db.session.add(admin)
        db.session.commit()
        print(f"Admin user {email} created successfully.")

if __name__ == "__main__":
    email = input("Enter Admin Email: ")
    password = input("Enter Admin Password: ")
    create_admin(email, password)

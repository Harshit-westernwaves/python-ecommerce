from flask import Flask, render_template
from flask_login import LoginManager
from models import db, User
import os

def create_app(test_config=None):
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'your_secret_key_here' # Change this in production
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///ecommerce.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    if test_config:
        app.config.update(test_config)

    db.init_app(app)

    login_manager = LoginManager()
    login_manager.login_view = 'auth.login'
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Register Blueprints (will create these files next)
    from routes.auth import auth as auth_blueprint
    app.register_blueprint(auth_blueprint)

    from routes.admin import admin as admin_blueprint
    app.register_blueprint(admin_blueprint)

    from routes.customer import customer as customer_blueprint
    app.register_blueprint(customer_blueprint)
    
    # Create database tables
    with app.app_context():
        db.create_all()

    return app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)

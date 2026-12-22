# app/__init__.py
from flask import Flask
from app.extensions import db, login_manager
from app.models import User
import os
from dotenv import load_dotenv

def create_app():
    app = Flask(__name__)
    
    # App Configurations
    load_dotenv()
    # Secret Key ke liye fallback add karein taaki app crash na ho
    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'fallback-secret-key-123')

    # Render PostgreSQL URL Fix
    db_url = os.getenv('DATABASE_URL', 'sqlite:///site.db')
    if db_url and db_url.startswith("postgres://"):
        db_url = db_url.replace("postgres://", "postgresql://", 1)

    app.config['SQLALCHEMY_DATABASE_URI'] = db_url

    # Initialize Extensions
    db.init_app(app)
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Register Blueprints
    from app.main.routes import main_bp
    from app.auth.routes import auth_bp
    from app.posts.routes import posts_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(posts_bp)

    with app.app_context():
        db.create_all()

    return app
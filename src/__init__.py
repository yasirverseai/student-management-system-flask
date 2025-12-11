from flask import Flask
from flask_jwt_extended import JWTManager

from src.models.student import Student
from src.models.teacher import Teacher
from src.models.admin import Admin

from src.routes.student import student_bp
from src.routes.admin import admin_bp
from src.routes.auth import auth_bp
from src.routes.teacher import teacher_bp
from src.db import db

def create_app():
    app = Flask(__name__)

    # JWT Configuration
    app.config['JWT_SECRET_KEY'] = 'your-secret-key-change-this'
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = 3600  # 1 hour
    
    app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/student_management_system'
    
    # Initialize extensions
    db.init_app(app)
    JWTManager(app)

    # Register blueprints
    app.register_blueprint(student_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(teacher_bp)

    with app.app_context():
        db.create_all()

    return app
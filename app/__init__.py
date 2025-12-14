from flask import Flask
from app.extensions import db, migrate
from app.config import Config


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    
    # Register blueprints
    from app.routes.voyage_routes import voyage_bp
    app.register_blueprint(voyage_bp)
    
    # Create tables
    with app.app_context():
        db.create_all()
    
    return app

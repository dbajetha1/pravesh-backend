from flask import Flask
from flask_cors import CORS
from flask_session import Session

# Import your blueprints
from app.api.v1.auth import auth_bp


def create_app():
    """
    Flask application factory
    """
    app = Flask(__name__)
    print(app)
    # Load configuration
    # app.config.from_object()
    
    # Enable CORS if needed
    CORS(app)
    
    # Enable server-side sessions
    # Configure session
    app.config['SESSION_TYPE'] = 'filesystem'
    app.config['SESSION_PERMANENT'] = False  # optional
    app.config['SESSION_USE_SIGNER'] = True  # optional
    app.config['SESSION_FILE_DIR'] = './flask_session/'  # optional path

    Session(app)
    Session(app)
    
    # Register blueprints
    app.register_blueprint(auth_bp, url_prefix="/auth")
    
    # Optional: Add other extensions here
    # e.g., db.init_app(app), migrate.init_app(app, db)
    
    return app
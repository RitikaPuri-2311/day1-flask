from flask import Flask
from dotenv import load_dotenv
from flask_cors import CORS
import os

def create_app():
    load_dotenv()

    app = Flask(__name__)
    CORS(app)

    app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")

    from app.routes.users import users_bp
    app.register_blueprint(users_bp)

    return app
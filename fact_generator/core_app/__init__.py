from flask import Flask
from google import genai
from config import Config
from .routes import bp

def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)
    api_key = app.config.get('GEMINI_API_KEY')
    client = genai.Client(api_key=api_key)
    app.client = client

    app.register_blueprint(bp)
    
    return app
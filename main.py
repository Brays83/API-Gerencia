from flask import Flask
from flask_cors import CORS
from Resistencia.interfaces.routes import resistencia_bp

def create_app():
    app = Flask(__name__)
    CORS(app) # Permitir conexión con GitHub Pages
    
    
    app.register_blueprint(resistencia_bp)
    
    return app

if __name__ == '__main__':
    app = create_app()
   
    app.run(host='0.0.0.0', port=81)
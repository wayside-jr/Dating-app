# app.py
from flask import Flask, jsonify
from flask_cors import CORS
from flask_jwt_extended import JWTManager
from models import db, bcrypt  # ✅ Import bcrypt from models
from auth import auth_bp
import os

app = Flask(__name__)

# ✅ Use absolute path for SQLite DB to avoid empty/misplaced files
BASE_DIR = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(BASE_DIR, 'dating.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'supersecretkey'

# ✅ Initialize extensions
CORS(app)             # Enable CORS for frontend communication
db.init_app(app)      # Initialize SQLAlchemy with app
bcrypt.init_app(app)  # Initialize Bcrypt for password hashing
jwt = JWTManager(app) # Initialize JWT for authentication

# ✅ Register blueprints
app.register_blueprint(auth_bp, url_prefix='/auth')

@app.route('/')
def index():
    return jsonify({"message": "Backend is working!"})

if __name__ == '__main__':
    # ✅ Create database tables inside app context
    with app.app_context():
        db.create_all()
        print(f"✅ Database initialized at: {os.path.join(BASE_DIR, 'dating.db')}")
    app.run(debug=True)

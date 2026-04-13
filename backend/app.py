from flask import Flask
from backend.database.db import close_db

app = Flask(__name__, static_folder='static', template_folder='templates')
app.secret_key = "notevault_secret_key_2025"  # Change this in production
# Register cleanup function
app.teardown_appcontext(close_db)
# Import and register routes
from backend.auth.routes import auth_bp
from backend.notes.routes import note_bp
app.register_blueprint(auth_bp)
app.register_blueprint(note_bp)
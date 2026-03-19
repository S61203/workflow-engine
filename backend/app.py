from flask import Flask
from flask_cors import CORS
from config import Config
from database import db
from models import Workflow, Step, Rule, Execution, ExecutionLog
from routes.workflow_routes import workflow_bp
from routes.steps_routes import step_bp
from routes.rule_routes import rule_bp
from routes.execution_routes import execution_bp

def create_app():
    app = Flask(__name__)

    app.register_blueprint(workflow_bp)
    app.register_blueprint(step_bp)
    app.register_blueprint(rule_bp)
    app.register_blueprint(execution_bp)
    
    # Load config
    app.config.from_object(Config)

    # Enable CORS (for frontend later)
    CORS(app)

    # Initialize DB
    db.init_app(app)

    # Create tables
    with app.app_context():
        db.create_all()

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)
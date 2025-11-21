from flask import Flask
import os

def create_app():
    # Ruta absoluta del proyecto
    base_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
    
    app = Flask(
        __name__,
        template_folder=os.path.join(base_dir, "templates"),
        static_folder=os.path.join(base_dir, "static")
    )

    from .routes import bp
    app.register_blueprint(bp)

    return app

app = create_app()


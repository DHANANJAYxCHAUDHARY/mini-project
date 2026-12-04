"""WSGI entry point for production servers (gunicorn)."""
from src.api.app import create_app

app = create_app()

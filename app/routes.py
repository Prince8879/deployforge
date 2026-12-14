from flask import Blueprint

main = Blueprint("main", __name__)


@main.route("/")
def home():
    return "Welcome to DeployForge!"


@main.route("/health")
def health():
    return {"status": "healthy"}
from flask import Blueprint
seeker = Blueprint('seeker', __name__)
from app.seeker import routes  # noqa

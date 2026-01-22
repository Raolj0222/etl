from flask import Flask
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config.from_object('app.config.Config')
db = SQLAlchemy(app)

from app.ingestion import data_ingestion
from app.processing import data_processing
from app.service import data_service

from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Recuerdo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(120), nullable=False)
    nota = db.Column(db.Text, nullable=True)
    fecha = db.Column(db.Date, nullable=False)
    imagen = db.Column(db.String(256), nullable=True)
    creado_en = db.Column(db.DateTime, default=datetime.utcnow)

class Cuento(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(120), nullable=False)
    texto = db.Column(db.Text, nullable=True)
    audio = db.Column(db.String(256), nullable=True)
    creado_en = db.Column(db.DateTime, default=datetime.utcnow)

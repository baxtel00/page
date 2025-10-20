import os
from flask import Flask, render_template, request, redirect, url_for, flash, send_from_directory
from config import Config
from models import db, Recuerdo, Cuento
from werkzeug.utils import secure_filename
from datetime import datetime

ALLOWED_IMG = {'png', 'jpg', 'jpeg', 'gif'}
ALLOWED_AUDIO = {'mp3', 'wav', 'ogg'}

def allowed_file(filename, allowed_set):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in allowed_set

app = Flask(__name__)
app.config.from_object(Config)

# Ensure upload folder exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

db.init_app(app)

@app.cli.command('init-db')
def init_db():
    with app.app_context():
        db.create_all()
        print('DB creada')

@app.route('/')
def index():
    # names and phrase are inserted here; change in templates/index.html if you want
    return render_template('index.html')

@app.route('/recuerdos')
def mostrar_recuerdos():
    recuerdos = Recuerdo.query.order_by(Recuerdo.fecha.desc()).all()
    return render_template('recuerdos.html', recuerdos=recuerdos)

@app.route('/cuentos')
def mostrar_cuentos():
    cuentos = Cuento.query.order_by(Cuento.creado_en.desc()).all()
    return render_template('cuentos.html', cuentos=cuentos)

# Simple admin panel (no auth initially)
@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST':
        tipo = request.form.get('tipo')
        if tipo == 'recuerdo':
            titulo = request.form.get('titulo')
            nota = request.form.get('nota')
            fecha = request.form.get('fecha')
            imagen = request.files.get('imagen')
            file_path = None
            if imagen and allowed_file(imagen.filename, ALLOWED_IMG):
                filename = secure_filename(imagen.filename)
                # store under imagenes/
                file_path = os.path.join('imagenes', filename)
                imagen.save(os.path.join(app.config['UPLOAD_FOLDER'], file_path))
            r = Recuerdo(titulo=titulo, nota=nota, fecha=datetime.fromisoformat(fecha).date(), imagen=file_path)
            db.session.add(r)
            db.session.commit()
            flash('Recuerdo añadido', 'success')
        elif tipo == 'cuento':
            titulo = request.form.get('titulo')
            texto = request.form.get('texto')
            audio = request.files.get('audio')
            file_path = None
            if audio and allowed_file(audio.filename, ALLOWED_AUDIO):
                filename = secure_filename(audio.filename)
                file_path = os.path.join('audios', filename)
                audio.save(os.path.join(app.config['UPLOAD_FOLDER'], file_path))
            c = Cuento(titulo=titulo, texto=texto, audio=file_path)
            db.session.add(c)
            db.session.commit()
            flash('Cuento añadido', 'success')
        return redirect(url_for('admin'))
    return render_template('admin.html')

# Serve uploaded files
@app.route('/uploads/<path:filename>')
def uploaded_file(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)

if __name__ == '__main__':
    app.run(debug=True)

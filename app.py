from flask import Flask, render_template, request
import os
from models import db, Usuario, Consola, Reserva

app = Flask(__name__)

# Configurar base de datos SQLite en la raíz del proyecto
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'gamers.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Inicializar SQLAlchemy con la aplicación Flask
db.init_app(app)

HORARIOS = ["10:00", "12:00", "14:00", "16:00", "18:00"]

def crear_bd_inicial():
    with app.app_context():
        db.create_all()
        # Insertar consolas iniciales si la tabla está vacía
        if Consola.query.count() == 0:
            consolas_iniciales = ["x box normal", "Xbox Series X", "x box 360"]
            for nombre in consolas_iniciales:
                consola = Consola(nombre=nombre)
                db.session.add(consola)
            db.session.commit()

# Inicializar base de datos
crear_bd_inicial()


@app.route("/", methods=["GET", "POST"])
def index():
    # Obtener todas las consolas registradas
    consolas = Consola.query.all()
    # Lista de horarios sugeridos para la reserva
    horarios_sugeridos = ["10:00", "11:00", "12:00", "13:00", "14:00", "15:00", "16:00", "17:00", "18:00", "19:00", "20:00"]
    # Duraciones de juego sugeridas (en horas)
    duraciones_sugeridas = [1, 2, 3, 4]

    if request.method == "POST":
        nombre = request.form["nombre"]
        email = request.form["email"]
        consola_id = int(request.form["consola_id"])
        horario = request.form["horario"]
        duracion = int(request.form["duracion"])

        # Verificar disponibilidad de la consola para ese horario
        reserva_existente = Reserva.query.filter_by(consola_id=consola_id, horario=horario).first()
        if reserva_existente:
            return render_template("mensaje.html",
                                   mensaje="No hay disponibilidad para esa consola en ese horario.")

        # Obtener o crear usuario
        usuario = Usuario.query.filter_by(email=email).first()
        if not usuario:
            usuario = Usuario(nombre=nombre, email=email)
            db.session.add(usuario)
            db.session.flush()

        # Registrar reserva
        reserva = Reserva(usuario_id=usuario.id, consola_id=consola_id, horario=horario, duracion=duracion)
        db.session.add(reserva)
        db.session.commit()

        return render_template("mensaje.html",
                               mensaje="Reserva exitosa")

    return render_template("index.html", 
                           consolas=consolas, 
                           horarios=horarios_sugeridos, 
                           duraciones=duraciones_sugeridas)


if __name__ == "__main__":
    app.run(debug=True)
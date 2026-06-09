from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Usuario(db.Model):
    __tablename__ = 'usuario'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), nullable=False)
    
    # Relationship to Reserva
    reservas = db.relationship('Reserva', backref='usuario', cascade='all, delete-orphan', lazy=True)

    def __repr__(self):
        return f"<Usuario {self.nombre}>"

class Consola(db.Model):
    __tablename__ = 'consola'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    
    # Relationship to Reserva
    reservas = db.relationship('Reserva', backref='consola', cascade='all, delete-orphan', lazy=True)

    def __repr__(self):
        return f"<Consola {self.nombre}>"

class Reserva(db.Model):
    __tablename__ = 'reserva'
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id', ondelete='CASCADE'), nullable=False)
    consola_id = db.Column(db.Integer, db.ForeignKey('consola.id', ondelete='CASCADE'), nullable=False)
    horario = db.Column(db.String(10), nullable=False)
    duracion = db.Column(db.Integer, nullable=False, default=1)

    def __repr__(self):
        return f"<Reserva Usuario:{self.usuario_id} Consola:{self.consola_id} Horario:{self.horario} Duracion:{self.duracion}h>"

from app import db


class Medico(db.Model):
    __tablename__ = 'medicos'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    especialidad = db.Column(db.String(100), nullable=False)

    # Relación: Un Médico tiene muchas Citas
    citas = db.relationship('Cita', backref='medico', lazy=True)

    def __repr__(self):
        return f'<Medico {self.nombre}>'


class Paciente(db.Model):
    __tablename__ = 'pacientes'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    telefono = db.Column(db.String(20), nullable=False)

    # Relación: Un Paciente tiene muchas Citas
    citas = db.relationship('Cita', backref='paciente', lazy=True)

    def __repr__(self):
        return f'<Paciente {self.nombre}>'


class Cita(db.Model):
    __tablename__ = 'citas'

    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.Date, nullable=False)
    hora = db.Column(db.Time, nullable=False)
    medico_id = db.Column(db.Integer, db.ForeignKey('medicos.id'), nullable=False)
    paciente_id = db.Column(db.Integer, db.ForeignKey('pacientes.id'), nullable=False)

    def __repr__(self):
        return f'<Cita {self.fecha} {self.hora}>'

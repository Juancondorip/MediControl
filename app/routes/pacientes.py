from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Paciente

bp_pacientes = Blueprint('bp_pacientes', __name__, template_folder='../templates')


@bp_pacientes.route('/')
def index():
    pacientes = Paciente.query.all()
    return render_template('pacientes/index.html', pacientes=pacientes)


@bp_pacientes.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        nombre = request.form['nombre']
        telefono = request.form['telefono']

        paciente = Paciente(nombre=nombre, telefono=telefono)
        db.session.add(paciente)
        db.session.commit()

        flash('Paciente registrado exitosamente.', 'success')
        return redirect(url_for('bp_pacientes.index'))

    return render_template('pacientes/create.html')


@bp_pacientes.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    paciente = Paciente.query.get_or_404(id)

    if request.method == 'POST':
        paciente.nombre = request.form['nombre']
        paciente.telefono = request.form['telefono']

        db.session.commit()

        flash('Paciente actualizado exitosamente.', 'success')
        return redirect(url_for('bp_pacientes.index'))

    return render_template('pacientes/edit.html', paciente=paciente)


@bp_pacientes.route('/delete/<int:id>')
def delete(id):
    paciente = Paciente.query.get_or_404(id)
    db.session.delete(paciente)
    db.session.commit()

    flash('Paciente eliminado exitosamente.', 'danger')
    return redirect(url_for('bp_pacientes.index'))

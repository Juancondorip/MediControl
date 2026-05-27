from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, flash
from app import db
from app.models import Cita, Medico, Paciente

bp_citas = Blueprint('bp_citas', __name__, template_folder='../templates')


@bp_citas.route('/')
def index():
    citas = Cita.query.all()
    return render_template('citas/index.html', citas=citas)


@bp_citas.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        fecha = datetime.strptime(request.form['fecha'], '%Y-%m-%d').date()
        hora = datetime.strptime(request.form['hora'], '%H:%M').time()
        medico_id = request.form['medico_id']
        paciente_id = request.form['paciente_id']

        cita = Cita(fecha=fecha, hora=hora, medico_id=medico_id, paciente_id=paciente_id)
        db.session.add(cita)
        db.session.commit()

        flash('Cita registrada exitosamente.', 'success')
        return redirect(url_for('bp_citas.index'))

    medicos = Medico.query.all()
    pacientes = Paciente.query.all()
    return render_template('citas/create.html', medicos=medicos, pacientes=pacientes)


@bp_citas.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    cita = Cita.query.get_or_404(id)

    if request.method == 'POST':
        cita.fecha = datetime.strptime(request.form['fecha'], '%Y-%m-%d').date()
        cita.hora = datetime.strptime(request.form['hora'], '%H:%M').time()
        cita.medico_id = request.form['medico_id']
        cita.paciente_id = request.form['paciente_id']

        db.session.commit()

        flash('Cita actualizada exitosamente.', 'success')
        return redirect(url_for('bp_citas.index'))

    medicos = Medico.query.all()
    pacientes = Paciente.query.all()
    return render_template('citas/edit.html', cita=cita, medicos=medicos, pacientes=pacientes)


@bp_citas.route('/delete/<int:id>')
def delete(id):
    cita = Cita.query.get_or_404(id)
    db.session.delete(cita)
    db.session.commit()

    flash('Cita eliminada exitosamente.', 'danger')
    return redirect(url_for('bp_citas.index'))

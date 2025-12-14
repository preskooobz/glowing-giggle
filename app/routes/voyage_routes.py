from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app.extensions import db
from app.models.voyage import Voyage
from datetime import datetime

voyage_bp = Blueprint('voyage', __name__)


@voyage_bp.route('/')
def index():
    """Page d'accueil avec la liste des voyages"""
    voyages = Voyage.query.order_by(Voyage.date_depart.desc()).all()
    return render_template('voyages/list.html', voyages=voyages)


@voyage_bp.route('/voyages')
def list_voyages():
    """Liste tous les voyages"""
    voyages = Voyage.query.order_by(Voyage.date_depart.desc()).all()
    return render_template('voyages/list.html', voyages=voyages)


@voyage_bp.route('/voyages/add', methods=['GET', 'POST'])
def add_voyage():
    """Ajouter un nouveau voyage"""
    if request.method == 'POST':
        try:
            voyage = Voyage(
                destination=request.form['destination'],
                pays=request.form['pays'],
                date_depart=datetime.strptime(request.form['date_depart'], '%Y-%m-%d'),
                date_retour=datetime.strptime(request.form['date_retour'], '%Y-%m-%d'),
                budget=float(request.form['budget']),
                description=request.form.get('description', ''),
                statut=request.form.get('statut', 'planifié')
            )
            db.session.add(voyage)
            db.session.commit()
            flash('Voyage ajouté avec succès!', 'success')
            return redirect(url_for('voyage.index'))
        except Exception as e:
            db.session.rollback()
            flash(f'Erreur lors de l\'ajout du voyage: {str(e)}', 'error')
    
    return render_template('voyages/add.html')


@voyage_bp.route('/voyages/edit/<int:id>', methods=['GET', 'POST'])
def edit_voyage(id):
    """Modifier un voyage existant"""
    voyage = Voyage.query.get_or_404(id)
    
    if request.method == 'POST':
        try:
            voyage.destination = request.form['destination']
            voyage.pays = request.form['pays']
            voyage.date_depart = datetime.strptime(request.form['date_depart'], '%Y-%m-%d')
            voyage.date_retour = datetime.strptime(request.form['date_retour'], '%Y-%m-%d')
            voyage.budget = float(request.form['budget'])
            voyage.description = request.form.get('description', '')
            voyage.statut = request.form.get('statut', 'planifié')
            
            db.session.commit()
            flash('Voyage modifié avec succès!', 'success')
            return redirect(url_for('voyage.index'))
        except Exception as e:
            db.session.rollback()
            flash(f'Erreur lors de la modification du voyage: {str(e)}', 'error')
    
    return render_template('voyages/add.html', voyage=voyage)


@voyage_bp.route('/voyages/delete/<int:id>', methods=['POST'])
def delete_voyage(id):
    """Supprimer un voyage"""
    try:
        voyage = Voyage.query.get_or_404(id)
        db.session.delete(voyage)
        db.session.commit()
        flash('Voyage supprimé avec succès!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Erreur lors de la suppression du voyage: {str(e)}', 'error')
    
    return redirect(url_for('voyage.index'))


@voyage_bp.route('/api/voyages', methods=['GET'])
def api_get_voyages():
    """API pour récupérer tous les voyages"""
    voyages = Voyage.query.order_by(Voyage.date_depart.desc()).all()
    return jsonify([voyage.to_dict() for voyage in voyages])


@voyage_bp.route('/api/voyages/<int:id>', methods=['GET'])
def api_get_voyage(id):
    """API pour récupérer un voyage spécifique"""
    voyage = Voyage.query.get_or_404(id)
    return jsonify(voyage.to_dict())

from app.extensions import db
from datetime import datetime


class Voyage(db.Model):
    __tablename__ = 'voyages'
    
    id = db.Column(db.Integer, primary_key=True)
    destination = db.Column(db.String(200), nullable=False)
    pays = db.Column(db.String(100), nullable=False)
    date_depart = db.Column(db.Date, nullable=False)
    date_retour = db.Column(db.Date, nullable=False)
    budget = db.Column(db.Float, nullable=False)
    description = db.Column(db.Text)
    statut = db.Column(db.String(50), default='planifié')  # planifié, en cours, terminé
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Voyage {self.destination}>'
    
    def to_dict(self):
        return {
            'id': self.id,
            'destination': self.destination,
            'pays': self.pays,
            'date_depart': self.date_depart.strftime('%Y-%m-%d'),
            'date_retour': self.date_retour.strftime('%Y-%m-%d'),
            'budget': self.budget,
            'description': self.description,
            'statut': self.statut,
            'created_at': self.created_at.strftime('%Y-%m-%d %H:%M:%S')
        }

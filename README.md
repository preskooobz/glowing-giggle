# Application de Gestion de Voyages

Une application web moderne pour gérer vos voyages avec Flask.

## Fonctionnalités

- ✈️ Ajouter, modifier et supprimer des voyages
- 📊 Statistiques sur vos voyages (planifiés, en cours, terminés)
- 💰 Gestion du budget
- 📅 Suivi des dates de départ et retour
- 🎨 Interface moderne et responsive
- 🔍 API REST pour l'intégration

## Technologies Utilisées

- **Backend**: Flask (Python)
- **Base de données**: SQLite avec SQLAlchemy
- **Frontend**: HTML5, CSS3 (avec design moderne)
- **Migrations**: Flask-Migrate

## Structure du Projet

```
gestion_voyage/
│
├── app/
│   ├── __init__.py          # Initialisation de l'application
│   ├── config.py            # Configuration
│   ├── extensions.py        # Extensions Flask
│   │
│   ├── models/              # Modèles de données
│   │   ├── __init__.py
│   │   └── voyage.py
│   │
│   ├── routes/              # Routes de l'application
│   │   ├── __init__.py
│   │   └── voyage_routes.py
│   │
│   ├── templates/           # Templates HTML
│   │   ├── base.html
│   │   └── voyages/
│   │       ├── list.html
│   │       └── add.html
│   │
│   └── static/              # Fichiers statiques
│       ├── css/
│       │   └── style.css
│       └── js/
│           └── main.js
│
├── instance/                # Dossier pour la base de données
│   └── app.db
│
├── run.py                   # Point d'entrée de l'application
├── requirements.txt         # Dépendances Python
└── README.md               # Ce fichier
```

## Installation

### Prérequis

- Python 3.8 ou supérieur
- pip

### Étapes d'installation

1. **Cloner ou télécharger le projet**

2. **Créer un environnement virtuel**

```bash
python -m venv venv
```

3. **Activer l'environnement virtuel**

Windows:
```bash
venv\Scripts\activate
```

Linux/Mac:
```bash
source venv/bin/activate
```

4. **Installer les dépendances**

```bash
pip install -r requirements.txt
```

5. **Créer le dossier instance**

```bash
mkdir instance
```

6. **Lancer l'application**

```bash
python run.py
```

L'application sera accessible à l'adresse: `http://localhost:5000`

## Utilisation

### Page d'accueil
- Affiche tous vos voyages avec des statistiques
- Cartes colorées selon le statut (planifié, en cours, terminé)

### Ajouter un voyage
- Cliquez sur "Nouveau Voyage" dans la navigation
- Remplissez le formulaire avec les informations du voyage
- Les champs requis sont: destination, pays, dates, budget

### Modifier un voyage
- Cliquez sur le bouton "Modifier" sur une carte de voyage
- Modifiez les informations souhaitées
- Enregistrez les modifications

### Supprimer un voyage
- Cliquez sur le bouton "Supprimer" sur une carte de voyage
- Confirmez la suppression

## API REST

L'application expose également une API REST:

### Endpoints disponibles

- `GET /api/voyages` - Liste tous les voyages
- `GET /api/voyages/<id>` - Récupère un voyage spécifique

Exemple de réponse:
```json
{
    "id": 1,
    "destination": "Paris",
    "pays": "France",
    "date_depart": "2025-06-01",
    "date_retour": "2025-06-10",
    "budget": 1500.00,
    "description": "Visite de la ville lumière",
    "statut": "planifié",
    "created_at": "2025-12-14 10:30:00"
}
```

## Configuration

Le fichier `app/config.py` contient les configurations:

- `SECRET_KEY`: Clé secrète pour les sessions (à changer en production)
- `SQLALCHEMY_DATABASE_URI`: Chemin vers la base de données

Pour la production, définissez ces variables d'environnement:
```bash
export SECRET_KEY="votre-clé-secrète-sécurisée"
export DATABASE_URL="postgresql://user:pass@localhost/dbname"
```

## Design et Interface

L'application utilise:
- **Palette de couleurs**: Dégradé violet/bleu moderne
- **Typographie**: Police Poppins de Google Fonts
- **Icônes**: Font Awesome 6
- **Responsive**: S'adapte à tous les écrans (mobile, tablette, desktop)
- **Animations**: Transitions fluides et effets hover

## Statuts des Voyages

- **Planifié**: Voyage à venir
- **En cours**: Voyage en cours
- **Terminé**: Voyage complété

## Base de Données

La base de données SQLite (`instance/app.db`) contient une table `voyages` avec:
- id (clé primaire)
- destination
- pays
- date_depart
- date_retour
- budget
- description
- statut
- created_at

## Développement

Pour contribuer au projet:

1. Créez une branche pour votre fonctionnalité
2. Effectuez vos modifications
3. Testez l'application
4. Soumettez une pull request

## Améliorations Futures

- [ ] Authentification utilisateur
- [ ] Upload de photos de voyage
- [ ] Export PDF des voyages
- [ ] Calendrier interactif
- [ ] Carte interactive avec les destinations
- [ ] Partage de voyages
- [ ] Application mobile

## Licence

Ce projet est libre d'utilisation pour des fins éducatives et personnelles.

## Support

Pour toute question ou problème, créez une issue sur le dépôt du projet.

---

**Bon voyage! ✈️🌍**

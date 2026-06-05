# SANIVote Portal

A modern voting system for institutional elections built with Django and a responsive frontend.

## Features

- **User Roles**: Student, Admin (with superuser creation)
- **Election Management**: Create, open, close, and reset elections
- **Candidate System**: Students can apply for posts with CGPA requirements, admins can add/approve/reject candidates
- **Voting**: Authenticated users can cast votes in open elections
- **Results**: Real-time election results with winner determination

## Tech Stack

- **Backend**: Django 4.2, Django REST Framework, SimpleJWT
- **Frontend**: Vanilla JavaScript, HTML5, CSS3 (no frontend framework)
- **Database**: SQLite (configurable for PostgreSQL in production)

## Setup & Installation

### Prerequisites
- Python 3.8+
- pip

### 1. Clone the repository
```bash
git clone https://github.com/abdulhakim1217/SaniVote-Portal.git
cd SaniVote-Portal
```

### 2. Create virtual environment
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run migrations
```bash
python manage.py migrate
```

### 5. Create superuser (admin)
```bash
python manage.py createsuperuser
```

### 6. Run development server
```bash
python manage.py runserver
```

Open http://127.0.0.1:8000 to access the application.

## API Endpoints

### Authentication
- `POST /login/` - Obtain JWT token (username/password)
- `POST /refresh/` - Refresh JWT token

### Registration
- `POST /student/register/` - Register as student (public)
- `POST /admin/register/` - Create admin (superuser only)

### Elections
- `GET /elections/` - List all elections
- `POST /elections/create/` - Create election (admin)
- `POST /elections/<id>/open/` - Open election (admin)
- `POST /elections/<id>/close/` - Close election (admin)
- `POST /elections/<id>/reset/` - Reset to draft (admin)
- `GET /elections/<id>/posts/` - List posts in election
- `GET /elections/<id>/posts/<id>/candidates/` - List candidates (all for admin, approved only for others)
- `POST /elections/<id>/posts/<id>/apply/` - Apply for candidacy (student)
- `POST /elections/<id>/posts/<id>/admin-add/` - Add candidate directly (admin)
- `GET /elections/<id>/vote-status/` - Check voting status
- `POST /elections/<id>/posts/<id>/vote/<id>/` - Cast vote (student)
- `GET /elections/<id>/results/` - Get election results

### Candidates
- `POST /candidates/<id>/approve/` - Approve candidate (admin)
- `POST /candidates/<id>/reject/` - Reject candidate (admin)

## Project Structure

```
.
├── myapp/
│   ├── models.py       # User, Election, Post, Candidate, Vote models
│   ├── views.py        # API endpoints and template views
│   ├── urls.py         # URL routing
│   ├── admin.py        # Django admin configuration
│   ├── serializers.py  # DRF serializers
│   └── migrations/     # Database migrations
├── templates/          # HTML templates
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── dashboard.html
│   ├── elections.html
│   ├── election_detail.html
│   ├── post_detail.html
│   ├── results.html
│   └── create_election.html
├── static/
│   ├── css/
│   │   └── global.css  # Dark theme stylesheet
│   └── js/
│       ├── api.js      # API wrapper and UI helpers
│       └── auth.js     # Token/session management
└── votingsystem/
    ├── settings.py
    ├── urls.py
    └── wsgi.py
```

## Usage

### For Students
1. Register an account at `/register/`
2. Login at `/login/`
3. Browse elections on `/elections-page/`
4. Apply for a post during open elections
5. Vote for approved candidates

### For Admins
1. Login with admin credentials
2. Create elections with multiple posts
3. Use "Add Candidate" form to add candidates directly
4. Approve/reject student applications
5. Open/close elections manually
6. View results after elections close

## Environment Variables

For production, set these in your environment:
- `DJANGO_SECRET_KEY` - Django secret key
- `DEBUG` - Set to False in production

## License

MIT License
# Development Setup Guide

## Quick Start (5 minutes)

### 1. Install Dependencies
```powershell
pip install -r requirements.txt
```

### 2. Run the Development Server
```powershell
python run.py
```

The app will start at `http://localhost:5000` with:
- ✅ Auto-reload on file changes
- ✅ Debug mode enabled
- ✅ SQLite database (no setup needed)
- ✅ Production-ready code

### 3. Login with Default Admin
- **Username**: `admin`
- **Email**: `admin@example.com`
- **Password**: `Admin@123`

---

## Complete Development Setup

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)

### Installation Steps

#### 1. Clone Repository
```bash
git clone <repository-url>
cd "Online Voting System"
```

#### 2. Create Virtual Environment (Optional but Recommended)
```powershell
# Windows
python -m venv venv
.\venv\Scripts\Activate.ps1

# Linux/Mac
python3 -m venv venv
source venv/bin/activate
```

#### 3. Install Dependencies
```powershell
pip install -r requirements.txt
```

#### 4. Run Development Server
```powershell
# Development mode (with auto-reload and debug)
python run.py

# Or production-ready mode (without Flask warning)
python run.py --production
```

---

## Database Configuration

### Using SQLite (Default - No Setup Needed)
The app automatically creates `instance/voting_system.db` on first run.

### Using MySQL (Optional)

#### 1. Create Database
```bash
mysql -u root -p
```

```sql
CREATE DATABASE online_voting_system;
USE online_voting_system;
SOURCE schema.sql;
EXIT;
```

#### 2. Configure .env File
```bash
# Copy example
copy .env.example .env

# Edit .env
DATABASE_URL=mysql+pymysql://root:password@localhost:3306/online_voting_system
FLASK_ENV=development
```

#### 3. Run Application
```powershell
python run.py
```

---

## Project Structure

```
Online Voting System/
├── app.py                      # Main Flask app & models
├── config.py                   # Configuration settings
├── run.py                      # Startup script
├── requirements.txt            # Dependencies
├── schema.sql                  # Database schema
│
├── routes/                     # API & Page routes
│   ├── __init__.py
│   ├── auth.py                # Login, Register, Verification
│   ├── admin.py               # Admin Dashboard & Management
│   └── voter.py               # Voter Dashboard & Voting
│
├── templates/                 # HTML Templates
│   ├── base.html              # Base layout
│   ├── login.html
│   ├── register.html
│   ├── index.html
│   ├── admin/
│   │   ├── dashboard.html
│   │   ├── add_candidate.html
│   │   ├── candidates.html
│   │   ├── view_voters.html
│   │   └── results.html
│   └── voter/
│       ├── dashboard.html
│       ├── candidates.html
│       ├── vote.html
│       └── confirmation.html
│
├── static/                    # Static Files
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
│
└── instance/                  # SQLite Database (auto-created)
    └── voting_system.db
```

---

## Features & Usage

### User Roles

#### Admin
- Login with admin credentials
- Add and manage candidates
- View registered voters
- View voting results
- Configure election settings

#### Voter
- Register and verify email
- Login with credentials
- View candidates
- Cast one vote (verified)
- View confirmation

### User Flow

**As a Voter:**
1. Register → Verify Email → Login → Vote → Confirmation

**As Admin:**
1. Login → Add Candidates → Monitor Voters → View Results

---

## Development Commands

### Run Development Server
```powershell
python run.py                  # Auto-reload enabled
python run.py --production     # Production-ready
```

### Access Points
- **Frontend**: `http://localhost:5000`
- **Admin Dashboard**: `http://localhost:5000/admin/dashboard`
- **Voter Dashboard**: `http://localhost:5000/voter/dashboard`

### Database Reset
```powershell
# Delete SQLite database (it auto-recreates)
Remove-Item instance/voting_system.db -Force

# Then run: python run.py
```

### Virtual Environment Management
```powershell
# Activate (Windows)
.\venv\Scripts\Activate.ps1

# Activate (Linux/Mac)
source venv/bin/activate

# Deactivate (any OS)
deactivate

# List installed packages
pip list

# Update packages
pip install --upgrade -r requirements.txt
```

---

## Troubleshooting

### Port 5000 Already in Use
```powershell
# Find process using port 5000
netstat -ano | findstr :5000

# Kill the process (Windows)
taskkill /PID <PID> /F

# Or use a different port in run.py
```

### Database Errors
```powershell
# Reset to fresh state
Remove-Item instance/voting_system.db -Force
python run.py
```

### Dependencies Issues
```powershell
# Reinstall all dependencies
pip install --force-reinstall -r requirements.txt
```

### Module Not Found
```powershell
# Make sure virtual environment is activated
.\venv\Scripts\Activate.ps1

# Then reinstall
pip install -r requirements.txt
```

---

## Security Notes for Development

- ✅ Passwords are bcrypt hashed
- ✅ CSRF protection enabled
- ✅ Votes are encrypted
- ✅ SQL injection prevention (SQLAlchemy ORM)
- ⚠️ Change `SECRET_KEY` in production
- ⚠️ Change `JWT_SECRET_KEY` in production
- ⚠️ Disable debug mode in production

---

## Next Steps

1. **Customize**: Modify templates, add features, change branding
2. **Test**: Create test accounts and test voting flow
3. **Deploy**: Follow [deployment/heroku.md](deployment/heroku.md) or [deployment/pythonanywhere.md](deployment/pythonanywhere.md)

---

## Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLAlchemy Docs](https://docs.sqlalchemy.org/)
- [Bootstrap 5 Docs](https://getbootstrap.com/docs/5.3/)
- [WTForms Documentation](https://wtforms.readthedocs.io/)

---

Happy coding! 🚀

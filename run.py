#!/usr/bin/env python
"""
Online Voting System - Startup Script
======================================
This script starts the Online Voting System application.
No virtual environment required - uses system Python.

Usage:
    python run.py

For development with SQLite (default):
    python run.py

For production with MySQL:
    Set environment variables in .env file
    FLASK_ENV=production
"""

import os
import sys

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app

if __name__ == '__main__':
    # Get Flask environment (defaults to 'development' which uses SQLite)
    env = os.environ.get('FLASK_ENV', 'development')
    
    print(f"Starting Online Voting System in {env} mode...")
    print("=" * 50)
    
    app = create_app(env)
    
    # Run the development server
    app.run(
        host='0.0.0.0',
        port=5000,
        debug=app.config.get('DEBUG', False)
    )

#!/usr/bin/env python
"""
Online Voting System - Startup Script
======================================
This script starts the Online Voting System application.

Usage:
    python run.py                    # Development mode (SQLite) with auto-reload
    python run.py --production       # Production mode (MySQL) with Waitress

For development with SQLite (default):
    python run.py

For production with MySQL:
    Set environment variables in .env file
    python run.py --production
"""

import os
import sys

# Add the current directory to Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app import create_app

if __name__ == '__main__':
    # Check if production mode is requested
    production_mode = '--production' in sys.argv
    
    # Explicitly set Flask environment
    if production_mode:
        os.environ['FLASK_ENV'] = 'production'
        env = 'production'
    else:
        os.environ['FLASK_ENV'] = 'development'
        env = 'development'
    
    print(f"Starting Online Voting System in {env} mode...")
    print("=" * 50)
    
    app = create_app(env)
    
    if production_mode:
        # Use Waitress for production-ready deployment
        try:
            from waitress import serve
            print("Using Waitress WSGI server (production-ready)")
            print("App running at http://localhost:5000")
            serve(app, host='0.0.0.0', port=5000, threads=4)
        except ImportError:
            print("ERROR: Waitress not installed. Install with: pip install waitress")
            sys.exit(1)
    else:
        # Use Flask development server with auto-reload
        print("Using Flask development server (auto-reload enabled)")
        print("App running at http://localhost:5000")
        print("\nPress CTRL+C to stop the server")
        app.run(
            host='0.0.0.0',
            port=5000,
            debug=True,
            use_reloader=True
        )

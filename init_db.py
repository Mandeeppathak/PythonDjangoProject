from app import app, db
import os

# Create the database and tables
with app.app_context():
    # Create the database directory if it doesn't exist
    os.makedirs('instance', exist_ok=True)
    
    # Create the uploads directory if it doesn't exist
    os.makedirs('static/uploads', exist_ok=True)
    
    # Create all database tables
    db.create_all()
    print("Database and tables created successfully!")
    print(f"Database location: {app.config['SQLALCHEMY_DATABASE_URI']}")

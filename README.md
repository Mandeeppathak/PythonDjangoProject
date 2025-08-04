# Healthcare Portal - User Authentication System

A Flask-based web application that provides user authentication for patients and doctors with separate dashboards.

## Features

- User registration with two account types: Patient and Doctor
- Secure login/logout functionality
- Profile picture upload
- Responsive design using Bootstrap 5
- SQLite database for data storage
- Form validation and error handling

## Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

## Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd windsurf-project
   ```

2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: .\venv\Scripts\activate
   ```

3. Install the required packages:
   ```bash
   pip install -r requirements.txt
   ```

## Configuration

1. Create a `.env` file in the root directory and add your secret key:
   ```
   SECRET_KEY=your-secret-key-here
   ```

## Running the Application

1. Initialize the database:
   ```bash
   python
   >>> from app import app, db
   >>> with app.app_context():
   ...     db.create_all()
   ```

2. Run the development server:
   ```bash
   python app.py
   ```

3. Open your web browser and navigate to `http://localhost:5000`

## Project Structure

```
windsurf-project/
├── app.py                 # Main application file
├── requirements.txt       # Python dependencies
├── .env                  # Environment variables
├── instance/             # Instance folder (created at runtime)
│   └── site.db          # SQLite database (created at runtime)
├── static/               # Static files (CSS, JS, images)
│   └── uploads/          # User-uploaded profile pictures
└── templates/            # HTML templates
    ├── base.html        # Base template
    ├── dashboard.html   # User dashboard
    ├── home.html        # Landing page
    ├── login.html       # Login page
    └── register.html    # Registration page
```

## Usage

1. **Registration**
   - Click on "Register" in the navigation bar
   - Select your account type (Patient or Doctor)
   - Fill in the registration form with your details
   - Upload a profile picture (optional)
   - Click "Sign Up" to create your account

2. **Login**
   - Click on "Login" in the navigation bar
   - Enter your email and password
   - Click "Login" to access your dashboard

3. **Dashboard**
   - View your profile information
   - See your account type and registration date
   - Logout when finished

## Security Notes

- Passwords are hashed before being stored in the database
- File uploads are validated for security
- CSRF protection is enabled for all forms
- Secure session management with Flask-Login

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

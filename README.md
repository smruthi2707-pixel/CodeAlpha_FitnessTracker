
# FitPulse — Fitness Tracker

### Track. Improve. Repeat.

FitPulse is a full-stack fitness tracking web application
developed as part of the CodeAlpha App Development Internship.

It helps users manage their fitness activities, monitor
hydration, record body weight, set personal fitness goals
and visualize their progress through interactive charts.

## Features

### User Authentication

- User registration, login and logout
- Secure password hashing using Django authentication
- Personalized dashboard
- User-specific fitness records
- Protected routes and object-level authorization

### Workout Tracking

- Add, view, edit and delete workouts
- Multiple workout categories
- Workout duration and personal notes
- Estimated calorie expenditure using MET values
- Workout history and activity statistics

### Hydration Tracking

- Record daily water intake
- Customize daily water goals
- Quick-add options for 100 ml, 250 ml and 500 ml
- Daily hydration progress indicator
- Edit and delete water intake records

### Weight Tracking

- Record body weight measurements
- View weight history
- Edit and delete weight records
- Track initial weight, latest weight and weight changes

### Fitness Goals

- Create and manage personal fitness goals
- Set target dates
- Mark goals as complete or incomplete
- View pending, completed and overdue goals
- Track overall goal completion progress

### Interactive Progress Analytics

- Workout duration bar chart
- Hydration progress line chart
- Body weight trend chart
- Daily, weekly and monthly filters
- Interactive chart tooltips
- Dynamic updates without page reloads
- Empty-data handling
- Locally bundled Chart.js library

### Responsive User Interface

- Navy, teal and emerald gradient theme
- Responsive dashboard
- Mobile, tablet and desktop layouts
- Consistent navigation and custom branding

## Technologies Used

| Technology | Purpose |
| --- | --- |
| Python | Backend programming |
| Django 5.2 | Web framework |
| SQLite | Database |
| HTML5 | Page structure |
| CSS3 | Styling and responsive design |
| JavaScript | Frontend interactivity |
| Chart.js | Data visualization |
| python-dotenv | Environment configuration |
| Git and GitHub | Version control |

## Application Architecture

    User / Browser
          |
          v
    Django URL Routing
          |
          v
    Views and Forms
          |
          v
    Django ORM
          |
          v
    SQLite Database

Django retrieves and processes user-specific fitness data.
Templates render the interface, while JavaScript and Chart.js
transform analytics data into interactive visualizations.

## Database Models

| Model | Purpose |
| --- | --- |
| User | Authentication and account management |
| Profile | User preferences and hydration goals |
| Workout | Workout activity records |
| WaterIntake | Daily water intake records |
| WeightRecord | Body weight measurements |
| Goal | Personal fitness goals |

All fitness records are associated with individual user
accounts.

## Project Structure

    CodeAlpha_FitnessTracker/
    |
    |-- fitpulse/
    |   |-- settings.py
    |   |-- urls.py
    |   |-- asgi.py
    |   |-- wsgi.py
    |
    |-- tracker/
    |   |-- migrations/
    |   |-- templates/
    |   |-- static/
    |   |-- admin.py
    |   |-- models.py
    |   |-- forms.py
    |   |-- views.py
    |   |-- urls.py
    |   |-- utils.py
    |   |-- tests.py
    |
    |-- .env.example
    |-- .gitignore
    |-- manage.py
    |-- requirements.txt
    |-- README.md

## Installation and Local Setup

### Prerequisites

- Python 3.11 or another compatible Python version
- Git
- A web browser

### 1. Clone the repository

```bash
git clone https://github.com/smruthi2707-pixel/CodeAlpha_FitnessTracker.git
cd CodeAlpha_FitnessTracker
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Activate on macOS or Linux:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using
`.env.example` as a reference.

Generate a Django secret key:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Add the generated key to the `.env` file:

```dotenv
SECRET_KEY='your-generated-secret-key'
DEBUG=True
```

Never share or commit the actual `.env` file.

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator account (optional)

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open the application:

http://127.0.0.1:8000/

Django administration:

http://127.0.0.1:8000/admin/

Register a new account to begin tracking fitness activities.

## Testing

FitPulse has been tested through manual functional testing
and Django's automated testing framework.

- 32 manual verification checks completed
- 29 automated test cases passed

Automated tests cover:

- Authentication
- Workout management
- Calorie estimation
- Input validation
- Hydration tracking
- Weight tracking
- Fitness goal completion
- User data isolation
- Analytics and dashboard statistics

Run the automated tests:

```bash
python manage.py test tracker -v 2
```

Run Django system checks:

```bash
python manage.py check
```

## Security and Privacy

- Django authentication and password hashing
- CSRF protection for form submissions
- Authentication-required fitness pages
- User-specific database queries
- Object-level authorization
- Server-side input validation
- Environment-based secret key configuration
- Private database and environment files excluded from Git

The repository does not include personal fitness records,
local database files or private environment credentials.

The included configuration is intended for local development.
Production deployment requires additional security settings.

## Calorie Estimation

Estimated calorie expenditure is calculated using
Metabolic Equivalent of Task (MET) values.

    Calories = (MET × 3.5 × Weight in kg × Duration in minutes) / 200

These calculations are approximate and depend on the
available recorded body weight and selected workout type.

## Learning Outcomes

Through this project, I developed practical experience in:

- Full-stack web development
- Django application architecture
- Relational database modeling
- CRUD operations
- User authentication and authorization
- Django ORM queries and aggregation
- Server-side form validation
- JavaScript event handling
- JSON data transfer
- Interactive data visualization
- Responsive web design
- Automated software testing
- Environment configuration
- Git and GitHub version control

## Future Enhancements

- Personalized fitness recommendations
- Additional workout analytics
- Fitness report exports
- Optional wearable device integration
- Production deployment with PostgreSQL

## Disclaimer

FitPulse is an educational fitness tracking application.
Calorie estimates and fitness statistics are informational
and are not intended to replace professional medical advice.

## Third-Party Libraries

Chart.js is distributed under the MIT License.
Its license is included with the bundled library in the
project's static JavaScript directory.

## Developer

**S Smruthi**

AI & Data Science Student

CodeAlpha App Development Internship

GitHub: https://github.com/smruthi2707-pixel

## Acknowledgements

Developed as part of the CodeAlpha App Development Internship.

Thanks to CodeAlpha for providing this opportunity to
strengthen my practical software development skills.

---

### FitPulse — Track. Improve. Repeat.

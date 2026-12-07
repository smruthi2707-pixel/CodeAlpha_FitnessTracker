
# FitPulse — Fitness Tracker

### Track. Improve. Repeat.

FitPulse is a full-stack fitness tracking web application designed to help users monitor their workouts, hydration, body weight and personal fitness goals through a secure and interactive dashboard.

Developed as part of the CodeAlpha App Development Internship.

---

## Live Demo

🌐 **[Launch FitPulse](https://fitpulse-liart-zeta.vercel.app/)**

Create an account, verify your email address and start tracking your fitness journey directly from your browser.

No local installation is required to access the live application.

---

## Project Objectives

- Encourage consistent fitness habits.
- Provide an organized platform for tracking fitness activities.
- Visualize personal fitness progress.
- Implement secure user authentication and email verification.
- Build a responsive full-stack web application.
- Gain practical experience in database management, testing and cloud deployment.

---

## Features

### User Authentication

- User registration and login
- Username and verified email-based login
- Email ownership verification
- Account activation through secure verification links
- Resend verification email functionality
- Forgot Password functionality
- Email-based password recovery
- Time-limited verification and password reset tokens
- Case-insensitive unique email addresses
- Secure logout
- User-specific data access

### Workout Tracking

- Add, view, edit and delete workouts
- Multiple workout categories
- Workout duration tracking
- Workout date and personal notes
- Automatic estimated calorie calculation
- Total workout statistics

Supported workout categories:

- Walking
- Running
- Cycling
- Swimming
- Yoga
- Strength Training
- Cardio
- Other Activities

### Water Intake Tracking

- Record daily water consumption
- Set personalized daily hydration goals
- Quick-add options for 100 ml, 250 ml and 500 ml
- Hydration progress visualization
- Remaining water intake calculation
- Edit and delete water records

### Weight Tracking

- Record body weight
- View weight history
- Monitor weight changes
- Edit and delete weight records
- Visualize weight trends over time

### Goal Management

- Create personal fitness goals
- Add goal descriptions and target dates
- Mark goals as completed or pending
- Identify overdue goals
- Edit and delete goals
- Monitor overall goal completion progress

### Interactive Dashboard

- Total workouts
- Total workout duration
- Estimated calories burned
- Daily hydration progress
- Latest recorded weight
- Overall weight change
- Goal completion statistics
- Interactive fitness charts

### Fitness Analytics

- Workout duration chart
- Water consumption chart
- Weight progress chart
- Daily analytics
- Weekly analytics
- Monthly analytics
- Interactive visualizations using Chart.js

### User Interface

- Responsive web design
- Navy, teal and emerald gradient theme
- Custom FitPulse branding
- Glass-style dashboard cards
- Mobile-friendly navigation
- Consistent forms and interactive components

### Administration

- Django administration panel
- User account management
- Fitness record management
- Email verification status monitoring
- Search and filtering options

---

## Technology Stack

| Category | Technology |
|---|---|
| Frontend | HTML5, CSS3, JavaScript |
| Backend | Python, Django 5.2 |
| Local Database | SQLite |
| Production Database | Neon PostgreSQL |
| Data Visualization | Chart.js |
| Authentication | Django Authentication |
| Email Service | Brevo Transactional Email API |
| Static File Management | WhiteNoise |
| Environment Management | Python-dotenv |
| HTTP Requests | Requests |
| Version Control | Git |
| Source Code Hosting | GitHub |
| Cloud Deployment | Vercel |
| Development Environment | Visual Studio Code |

---

## Application Architecture

FitPulse follows Django's Model-View-Template (MVT) architecture.

### Model

Manages database structure, relationships, validation and data storage.

### View

Handles user requests, application logic, authentication, database operations and responses.

### Template

Displays dynamic content through HTML, CSS, JavaScript and Django Template Language.

### Application Workflow

```text
User
  |
Web Browser
  |
Django URL Routing
  |
Django Views
  |
Application Logic
  |
Django Models and ORM
  |
SQLite / PostgreSQL Database
  |
Django Templates
  |
User Interface
```

### Email Workflow

```text
User Registration / Password Reset
                |
          Django Backend
                |
       Secure Token Generation
                |
         Brevo Email API
                |
          User Email Inbox
                |
     Verification / Reset Link
                |
       Django Token Validation
                |
    Account Verification / Password Update
```

---

## Database Models

| Model | Purpose |
|---|---|
| User | Stores account and authentication information |
| Profile | Stores user preferences and email verification status |
| Workout | Stores workout activities, duration and calorie estimates |
| WaterIntake | Stores daily water consumption records |
| WeightRecord | Stores body weight measurements |
| Goal | Stores personal fitness goals and completion status |

The application uses one-to-one and foreign key relationships to associate fitness records with individual users.

---

## Calorie Estimation

FitPulse estimates calories burned using Metabolic Equivalent of Task (MET) values.

### Formula

```text
Calories Burned = (MET × 3.5 × Weight in kg × Duration in minutes) / 200
```

Example:

```text
Activity: Running
MET Value: 8
Weight: 60 kg
Duration: 30 minutes

Calories Burned = (8 × 3.5 × 60 × 30) / 200

Estimated Calories Burned = 252 kcal
```

Calorie estimates are calculated using the latest available weight record on or before the workout date.

If no suitable weight record is available, the calorie estimate is left unavailable.

These values are approximate and may vary depending on individual fitness levels, exercise intensity and other factors.

---

## Project Structure

```text
CodeAlpha_FitnessTracker/
│
├── fitpulse/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── tracker/
│   ├── migrations/
│   │
│   ├── static/
│   │   └── tracker/
│   │       ├── css/
│   │       │   └── style.css
│   │       ├── js/
│   │       │   ├── charts.js
│   │       │   └── chart.umd.min.js
│   │       └── images/
│   │           └── fitpulse-logo.png
│   │
│   ├── templates/
│   │   └── tracker/
│   │
│   ├── admin.py
│   ├── apps.py
│   ├── backends.py
│   ├── email_backend.py
│   ├── forms.py
│   ├── models.py
│   ├── tests.py
│   ├── tokens.py
│   ├── urls.py
│   ├── utils.py
│   └── views.py
│
├── .env.example
├── .gitignore
├── manage.py
├── README.md
├── requirements.txt
└── vercel.json
```

Local environment files, virtual environments, database files and backups are excluded from version control.

---

## Local Installation and Setup

### Prerequisites

- Python
- Git
- pip
- A web browser

### Step 1: Clone the Repository

```bash
git clone https://github.com/smruthi2707-pixel/CodeAlpha_FitnessTracker.git
```

### Step 2: Navigate to the Project Folder

```bash
cd CodeAlpha_FitnessTracker
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

macOS or Linux:

```bash
source venv/bin/activate
```

### Step 5: Install Dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 6: Generate a Django Secret Key

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

### Step 7: Configure Environment Variables

Create a `.env` file in the project root using `.env.example` as a reference.

For local development:

```env
SECRET_KEY=replace-with-your-generated-secret-key
DEBUG=True
BREVO_API_KEY=replace-with-your-brevo-api-key
BREVO_SENDER_EMAIL=your-email@example.com
BREVO_SENDER_NAME=FitPulse
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

The console email backend displays verification and password reset emails in the terminal during local development.

To enable real email delivery, configure a valid Brevo API key and verified sender email, then change the email backend to:

```env
EMAIL_BACKEND=tracker.email_backend.BrevoEmailBackend
```

Never commit actual credentials or the `.env` file to GitHub.

### Step 8: Apply Database Migrations

```bash
python manage.py migrate
```

### Step 9: Create an Administrator Account (Optional)

```bash
python manage.py createsuperuser
```

### Step 10: Start the Development Server

```bash
python manage.py runserver
```

Open the application:

```text
http://127.0.0.1:8000/
```

Administrator panel:

```text
http://127.0.0.1:8000/admin/
```

---

## How to Use FitPulse

1. Open the application.
2. Register using a username, email address and password.
3. Check your inbox for the verification email.
4. Open the verification link and confirm your registration password.
5. Log in using your username or verified email address.
6. Record your body weight.
7. Add workouts and track estimated calories burned.
8. Set your daily hydration goal.
9. Record water consumption.
10. Create and manage personal fitness goals.
11. Monitor your progress through the interactive dashboard.
12. Log out securely after use.

If you forget your password, use the Forgot Password option on the login page. Password recovery is available for eligible accounts with verified email addresses.

---

## Security Features

FitPulse implements several application-level security measures:

- Django password hashing
- Password validation
- CSRF protection
- Login-required access control
- User-specific database queries
- Ownership validation for fitness records
- Email ownership verification
- Time-limited verification tokens
- Time-limited password reset tokens
- Verification password confirmation
- Case-insensitive email uniqueness
- POST-based deletion and account actions
- Environment-based secret management
- HTTPS configuration in production
- Secure session and CSRF cookies in production
- Production debug mode disabled
- Generic password recovery responses

Verification and password reset links are configured to expire after 30 minutes.

The implemented safeguards provide a foundation for application security but do not constitute a comprehensive security audit.

---

## Testing and Quality Assurance

FitPulse was tested during development and after production deployment.

| Testing Category | Checks Passed |
|---|---:|
| Automated Django Tests | 37 |
| Initial Manual Functionality Checks | 32 |
| Manual Email Verification Checks | 31 |
| Live Production Checks | 20 |

### Testing Coverage

- Homepage and navigation
- User registration
- Username and email authentication
- Email verification
- Verification token validation
- Password recovery eligibility
- Password reset functionality
- Workout CRUD operations
- Water intake tracking
- Weight tracking
- Goal management
- Dashboard statistics
- Fitness analytics
- User data isolation
- Unauthorized access prevention
- Production email delivery
- Database persistence
- Responsive design

### Run Automated Tests

```bash
python manage.py test
```

Expected result:

```text
Ran 37 tests
OK
```

### Run Django System Checks

```bash
python manage.py check
```

### Check Package Dependencies

```bash
python -m pip check
```

Automated tests should be run against a local or dedicated testing database, not the production database.

---

## Deployment

FitPulse is deployed using Vercel and Neon PostgreSQL.

### Production Architecture

```text
User
  |
HTTPS
  |
Vercel
  |
Django Application
  |
  |---- Neon PostgreSQL Database
  |
  |---- Brevo Transactional Email API
  |
  |---- WhiteNoise Static Files
```

### Production Services

| Service | Purpose |
|---|---|
| Vercel | Application hosting and deployment |
| Neon | Persistent PostgreSQL database |
| Brevo | Verification and password recovery emails |
| GitHub | Source code management and deployment integration |
| WhiteNoise | Static file management |

### Production Environment Variables

```text
SECRET_KEY
DATABASE_URL
DEBUG
BREVO_API_KEY
BREVO_SENDER_EMAIL
BREVO_SENDER_NAME
EMAIL_BACKEND
```

Production credentials are configured privately through Vercel environment variables.

Database migrations must be applied to the production database when required.

The local SQLite database and production PostgreSQL database are separate environments.

---

## Limitations and Maintenance

- Fitness information is entered manually by users.
- Calorie calculations are estimates rather than exact measurements.
- Automatic step counting, GPS tracking and wearable integrations are not currently supported.
- Custom authentication rate limiting has not been implemented.
- Public authentication endpoints may be vulnerable to repeated requests and email quota exhaustion.
- Email delivery depends on Brevo service availability, sender configuration and usage limits.
- The Brevo API key requires renewal before expiration and may expire due to inactivity.
- Administrators must clear pending verification status when deliberately disabling pending accounts.
- Existing unverified accounts must verify their email before using email-based login or password recovery.
- Hosting and database availability depend on the respective service providers and their free-plan policies.
- Continuous availability and permanent free hosting are not guaranteed.
- Periodic database backups and dependency updates are recommended.

---

## Future Enhancements

- Authentication and email request rate limiting
- Automatic step counting
- Wearable device integration
- GPS-based workout tracking
- Personalized workout recommendations
- Nutrition and meal tracking
- BMI calculation
- Fitness reminders
- Achievement badges
- Downloadable fitness progress reports
- Advanced analytics
- Progressive Web App support
- Expanded automated security testing

---

## Learning Outcomes

Through the development of FitPulse, practical experience was gained in:

- Full-stack web application development
- Python programming
- Django MVT architecture
- Django ORM and database relationships
- Database migrations
- CRUD operations
- Form handling and validation
- User authentication and authorization
- Email API integration
- Secure token generation
- Password recovery workflows
- Responsive frontend development
- JavaScript-based data visualization
- Automated software testing
- Debugging and troubleshooting
- Environment variable management
- Git and GitHub workflows
- PostgreSQL database integration
- Cloud deployment and production configuration

---

## Disclaimer

FitPulse is an educational fitness tracking application developed as part of an internship project.

The application is intended for general fitness monitoring and educational purposes. It does not provide medical advice, diagnosis or treatment.

Calorie estimates, hydration goals and fitness statistics should not be considered substitutes for professional healthcare guidance.

---

## Acknowledgements

- CodeAlpha — Internship opportunity
- Django — Web development framework
- Chart.js — Interactive data visualization
- Neon — PostgreSQL database hosting
- Vercel — Cloud application hosting
- Brevo — Transactional email service
- WhiteNoise — Static file management

Chart.js is distributed under the MIT License. Its license information is included with the corresponding third-party files.

---

## Developer

**S Smruthi**

AI & Data Science Student

CodeAlpha App Development Intern

GitHub: [smruthi2707-pixel](https://github.com/smruthi2707-pixel)

---

## Project Information

| Detail | Information |
|---|---|
| Project Name | FitPulse |
| Project Type | Full-Stack Fitness Tracker |
| Internship | CodeAlpha App Development |
| Project Status | Completed and Deployed |
| Backend Framework | Django |
| Development Year | 2026 |
| Developer | S Smruthi |

---

## Project Links

- [Live Application](https://fitpulse-liart-zeta.vercel.app/)
- [GitHub Repository](https://github.com/smruthi2707-pixel/CodeAlpha_FitnessTracker)

---

### FitPulse

**Track. Improve. Repeat.**

Developed with dedication by S Smruthi.

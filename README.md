# StudyTrack

## Overview

StudyTrack is a web-based educational platform developed using Django, JavaScript, HTML, CSS, Bootstrap, and SQLite. The goal of the platform is to help students organize their studies, track their progress, and improve productivity through interactive learning tools.

Users can create accounts, log in securely, access study materials, complete lessons, and track their learning progress through a personalized dashboard.

The project was created as the final Capstone project for CS50 Web Programming with Python and JavaScript.

---

## Features

- User registration
- User authentication (login system)
- Personalized dashboard
- Study timer (Pomodoro-inspired)
- Progress tracking
- Mathematics subject module
- Percentage lesson
- Fractions lesson
- Interactive exercises
- Lesson completion tracking
- Responsive design

---

## Technologies Used

- Python
- Django
- HTML
- CSS
- Bootstrap
- JavaScript
- SQLite

---

## Distinctiveness and Complexity

StudyTrack is distinct from all other projects completed during CS50 Web Programming.

Unlike the social network project, StudyTrack is not designed as a platform for communication between users. Instead, it focuses on educational progress tracking and study organization.

Unlike the commerce project, the application does not involve product sales, auctions, shopping carts, or transactions. Its primary purpose is educational content management.

The platform combines multiple concepts learned throughout the course into a single educational system.

The project uses Django models to manage educational content and track user progress. Authentication allows users to create accounts and maintain their own learning records. JavaScript is used to provide client-side interactivity through the study timer and lesson exercises.

The application includes a dashboard that consolidates progress information, learning resources, and lesson completion data.

Complexity comes from integrating:

- User authentication
- Database models
- Dynamic routing
- Dashboard design
- Progress tracking
- Front-end interactivity
- Educational content organization

Instead of being a simple informational website, StudyTrack functions as a study management platform where users can interact with learning materials and monitor their advancement over time.

---

## Project Structure

### tracker/

Contains the main Django application.

#### models.py

Defines the database structure, including:

- Subject
- Topic
- Progress

#### views.py

Handles all application views:

- Home page
- Login page
- Registration page
- Dashboard
- Mathematics page
- Percentage lesson
- Fractions lesson

#### urls.py

Contains routing definitions for the application.

#### templates/

Contains all HTML templates:

- home.html
- login.html
- register.html
- dashboard.html
- matematica.html
- porcentagem.html
- fracoes.html

---

### studytrack/

Contains Django project configuration.

#### settings.py

Application settings and installed apps.

#### urls.py

Root URL configuration.

---

### manage.py

Main Django management file.

---

## How to Run

1. Create and activate a virtual environment.

2. Install dependencies:

```bash
pip install django
```

3. Apply migrations:

```bash
python manage.py migrate
```

4. Run the server:

```bash
python manage.py runserver
```

5. Open:

```text
http://127.0.0.1:8000
```

---

## Additional Information

The project currently contains a Mathematics module with Percentage and Fractions lessons. Each lesson includes theory, examples, and simple exercises.

The dashboard includes a study timer and tracks completed lessons through the Progress model.

Future improvements could include:

- Additional subjects
- More lessons
- Real study statistics
- Achievement system
- Advanced progress analytics

---

## Author

Isabela

CS50 Web Programming with Python and JavaScript - Capstone Project.

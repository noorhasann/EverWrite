# EverWrite

**A home for ideas that deserve to last.**

EverWrite is a content publishing platform built with Flask. It gives users a place to create, manage, and publish their writing, with account-based access and a structured backend that can grow alongside the product.

This project was developed as the final project of my **14 Days of Flask Challenge**. It brings together the concepts explored throughout the challenge—from routing and templates to authentication, database modelling, REST APIs, modular architecture, and deployment.

<p align="center">
  <a href=""><strong>Explore the live application →</strong></a>
</p>

---

## About EverWrite

Publishing should be about sharing ideas, not wrestling with the tools behind them.

EverWrite is an early version of a platform for creating and managing written content. Users can create an account, publish posts, and manage the content they own. The project is also a practical demonstration of how a Flask application can be organised as a maintainable, full-stack product rather than a single-file application.

The current release focuses on the core publishing workflow. The roadmap outlines how it could evolve with richer discovery, community, and content-management capabilities.

## What you can do

- **Create an account** and sign in.
- **Write and publish posts** from an authenticated account.
- **Manage your writing** by editing or deleting your own posts.
- **Read published posts** through the application.
- **Access post data** through the REST API.

### Platform capabilities

- User registration and authentication
- Login and logout
- User-specific post ownership
- Create, read, update, and delete (CRUD) operations
- RESTful API endpoint returning JSON
- Form handling and validation with Flask-WTF
- Flash messages for user feedback
- Modular Flask Blueprints
- Application Factory Pattern
- Responsive interface using Jinja2 templates and Tailwind CSS
- Deployment on Render

## Technology

| Area | Technologies |
|---|---|
| Backend | Python, Flask |
| Authentication | Flask-Login |
| Forms and validation | Flask-WTF |
| Database | SQLite, Flask-SQLAlchemy, SQLAlchemy ORM |
| Frontend | HTML5, Jinja2, Tailwind CSS |
| API | REST, JSON |
| Hosting | Render |

## Application structure

EverWrite uses Flask Blueprints to separate application responsibilities and the Application Factory Pattern to initialise the application and its extensions.

```text
app/
├── __init__.py          # Application factory (create_app)
├── extensions.py        # Shared extensions (SQLAlchemy, LoginManager)
├── models.py            # User and post models
├── main/                # Landing page and dashboard
│   ├── __init__.py
│   └── routes.py
├── auth/                # Signup, login, and logout
│   ├── __init__.py
│   ├── forms.py
│   └── routes.py
├── post/                # Post management and API routes
│   ├── __init__.py
│   ├── forms.py
│   └── routes.py
└── templates/           # Jinja2 templates
    ├── main/
    ├── auth/
    └── post/

screenshots/
├── home.png
├── login.png
├── register.png
├── dashboard.png
├── create-post.png
└── api.png

README.md
.gitignore
requirements.txt
run.py                   # Application entry point
```

This is the application directory structure. In the challenge repository, the Day 14 project may sit inside its own folder.

## How it works

### Authentication and content ownership

Authentication is handled with Flask-Login. Users can register, sign in, and access routes that require authentication. Posts are associated with the user who created them, allowing users to manage their own content.

### Data model

The application uses SQLAlchemy ORM for database operations. Its main models are:

- **User** — stores account and authentication information.
- **Post** — stores post content and a relationship to its author.

### REST API

The project includes a versioned API endpoint for retrieving post data:

```http
GET /api/v1/posts
```

The API returns JSON and uses HTTP status codes including `200 OK`, `201 Created`, `400 Bad Request`, and `404 Not Found` where appropriate to the operation.

### Modular application design

The codebase is divided into `main`, `auth`, and `post` Blueprints. The `create_app()` factory configures the application, initialises extensions, and registers the Blueprints. This keeps responsibilities separated and makes the application easier to maintain, test, and extend.

## Run locally

### Requirements

- Python 3
- Git
- pip

### 1. Clone the repository

```bash
git clone https://github.com/noorhasann/14-Days-of-Flask-Challenge.git
cd 14-Days-of-Flask-Challenge
```

### 2. Navigate to the Day 14 application folder

The project is part of the 14 Days of Flask Challenge repository. Navigate into the folder containing `run.py` and `requirements.txt` before continuing.

### 3. Create and activate a virtual environment

```bash
python -m venv venv
```

**Windows (PowerShell):**

```powershell
.\venv\Scripts\Activate.ps1
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start the application

```bash
python run.py
```

Open [http://127.0.0.1:5000/](http://127.0.0.1:5000/) in your browser.

## Screenshots

The following screenshots show the current application interface.

| Home | Login |
|---|---|
| ![EverWrite home page](screenshots/home.png) | ![EverWrite login page](screenshots/login.png) |

| Dashboard | Create a post |
|---|---|
| ![EverWrite dashboard](screenshots/dashboard.png) | ![EverWrite create post page](screenshots/create-post.png) |

### API

![EverWrite API response](screenshots/api.png)

## Roadmap

These are potential next steps; they are not part of the current release yet.

- [ ] Migrate from SQLite to PostgreSQL
- [ ] User profile pages
- [ ] Comments and discussion
- [ ] Likes and bookmarks
- [ ] Content search
- [ ] Pagination
- [ ] Admin dashboard
- [ ] Password reset
- [ ] Email verification
- [ ] Automated tests
- [ ] Docker support
- [ ] CI/CD pipeline
- [ ] Production-grade logging

## Learning outcomes

Building EverWrite helped me apply the following concepts in a working application:

- Flask fundamentals, routing, and HTTP methods
- Jinja2 templates and template inheritance
- Forms and validation
- SQLAlchemy ORM and database relationships
- User authentication with Flask-Login
- CRUD workflows
- REST API development, JSON serialization, and HTTP status codes
- Flask Blueprints and modular architecture
- Application Factory Pattern
- Environment configuration and deployment

## Project links

- **Live application:** 
- **Source repository:** https://github.com/noorhasann/14-Days-of-Flask-Challenge

> **Hosting note:** The live demo is hosted on Vercel's free hosting environment. After a period of inactivity, the first request may take a little longer while the service starts up.

## About the creator

**Noor Hasan Shaikh**  
Computer Science & Engineering — Artificial Intelligence and Machine Learning  
Interested in Python, backend development, data science, and AI/ML.

---

If EverWrite interests you, feel free to explore the project and share feedback.

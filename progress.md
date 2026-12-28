# Progress Log

## 2026-07-31

- Created repository
- Installed Django 6.0.7
- Set up repository structure
- Prepared for Module 1 of the Meta Django course
  
 ## 2026-08-01

- Completed Django course introduction.
- Reviewed development environment requirements.
- Configured VS Code for Django development.
- Installed Python, Pylance, Python Debugger, Django, SQLite Viewer, Markdown All in One, and Error Lens extensions.
- Prepared repository structure for notes, exercises, projects, and reflections.
- Ready to begin creating the first Django project.

  ## 2026-08-02

### Django Web Framework

Completed the Django environment setup and introductory course readings.

### Progress

- Completed:
  - Working with virtual environments on your local machine
  - Working with labs in this course
  - Additional resources

### Local Development Environment

- Created my first Django virtual environment (`env`).
- Activated the virtual environment using Git Bash.
- Explored the virtual environment directory structure (`Lib`, `Scripts`, `pyvenv.cfg`).
- Verified the active Python interpreter and `pip` location.
- Installed Django inside the virtual environment.
- Updated `pip` to the latest version.
- Verified the installation using:
  - `django-admin --version`
  - `pip list`
  - `pip show django`

### Commands Practiced

```bash
py -m venv env
source env/Scripts/activate
python --version
pip --version
which pip
which python
pip list
pip show django
django-admin --version
python -m site
python -c "import sys; print(sys.executable)"
```

### Reflection

Today's goal was not to build a Django application but to understand the development environment that Django runs inside.

Rather than simply installing Django, I explored how the virtual environment works, where Python and pip are located, how packages are isolated from the global installation, and how to verify that the correct interpreter is being used.

This gives me a stronger foundation before beginning Django projects and applications in the next section of the course.

## 2026-08-03

### Meta Django Web Framework
Module 1 – Projects and Apps

Completed:
- Projects and Apps Overview
- Project Structure
- Creating Your First Project
- Knowledge Check: Projects and Apps

Notes:
- Learned the difference between a Django project and a Django app.
- Learned the purpose of core project files:
  - manage.py
  - settings.py
  - urls.py
  - __init__.py
  - asgi.py
  - wsgi.py
- Learned common Django management commands:
  - django-admin startproject
  - python manage.py startapp
  - python manage.py runserver
  - python manage.py makemigrations
  - python manage.py migrate
  - python manage.py shell
- Continued building handwritten architecture diagrams and command references.

Knowledge Check:
- Attempt 1: 20%
- Attempt 2: 80% (Pass)

Reflection:
Today's focus was understanding how Django organizes projects and apps rather than writing application code. I spent time understanding the purpose of the project structure and how the management commands fit into the backend development workflow. My handwritten notes and diagrams continue to help connect the commands to the overall request → application → database flow.

# Progress Log — 2026-08-07

## Meta Back-End Developer Professional Certificate
**Course:** Django Web Framework

### Completed

- Created my first Django project using:
  - `py -m django startproject myproject`
- Explored the generated project structure.
- Identified the purpose of the core project files:
  - `manage.py`
  - `settings.py`
  - `urls.py`
  - `asgi.py`
  - `wsgi.py`
  - `__init__.py`
- Created my first Django application:
  - `py manage.py startapp myapp`
- Examined the automatically generated app files:
  - `admin.py`
  - `apps.py`
  - `models.py`
  - `views.py`
  - `tests.py`
  - `migrations/`
- Verified the project with:
  - `py manage.py check`
- Started the local development server:
  - `py manage.py runserver`
- Successfully opened the Django welcome page at:
  - `http://127.0.0.1:8000/`
- Successfully accessed the Django Admin login page.
- Learned that Django ships with many built-in features ("batteries included"), including the Admin interface, authentication, sessions, and migrations.
- Reviewed the distinction between a **Django project** and a **Django app**.
- Confirmed the generated project files were correctly staged in Git while leaving the SQLite database untracked.

### Assessment

- Completed the "Creating your first project and app" lab locally.
- Passed the Coursera self-review on the **first attempt** with a **100%** score.

### Key Takeaways

- A **project** manages the overall Django configuration.
- An **app** contains a specific feature or piece of functionality.
- Django generates a large amount of project structure automatically.
- `manage.py` is the primary command-line tool used during development.
- The development server makes it easy to test changes locally before deployment.
- The Admin interface is available immediately after project creation, demonstrating Django's "batteries included" philosophy.
  
  ## 2026-08-08 — Django Applications and MVT

- Continued Module 1: Introduction to Django.
- Reviewed Django project and application structure.
- Reinforced the difference between `django-admin` and `manage.py`.
- Reviewed common Django management commands.
- Completed the discussion on challenges encountered while creating a first Django app.
- Completed the **Knowledge Check: Applications**.
  - Attempt 1: 20%
  - Attempt 2: 40%
  - Attempt 3: 60%
  - Attempt 4: 80% — Passed
- Continued into **Web Frameworks and MVT**.
- Reviewed what a web framework provides and how Django organizes backend applications.
- Studied Django's Model-View-Template (MVT) architecture.
- Connected MVT to the backend request/response lifecycle.
- Completed the **Knowledge Check: Web Frameworks and MVT**.
  - Attempt 1: 40%
  - Attempt 2: 40%
  - Attempt 3: 100% — Passed

### Backend Connection

`Client → Request → URL Routing → View → Model → Database → Template/Response → Client`

### Reflection

Today reinforced how Django organizes a backend application rather than just how to create its files. The Applications knowledge check took four attempts, improving from 20% to 80%. The Web Frameworks and MVT knowledge check took three attempts, going from 40% to 40% and then 100%. Reviewing the mistakes between attempts helped reinforce the distinction between Django's project structure, applications, and MVT architecture.

Next session: continue Module 1 on 2026-08-09.

## 2026-08-09

### Module 1 — Introduction to Django

- Completed Web Frameworks and MVT notes.
- Reviewed Django's Model-View-Template architecture.
- Connected Django's request flow to:
  `Client → Request → URL Dispatcher → View → Model / Database → Template → Response`
- Completed the Module 1 graded quiz.
- Quiz progression:
  - Attempt 1: 60%
  - Attempt 2: 80% — Passed
- Completed Module 1: Introduction to Django.
- Next: Module 2 — Views. 

### Django Views and URL Configuration

- Started Module 2 — Views.
- Created a new Django project for view and URL routing practice.
- Created and configured the `myapp` Django application.
- Created a `home()` view using `HttpResponse`.
- Added HTML output for the Little Lemon test page.
- Created `myapp/urls.py` for application-level URL routing.
- Connected project-level URLs to application URLs using `include()`.
- Registered `myapp` in `INSTALLED_APPS`.
- Troubleshot a `ModuleNotFoundError` caused by the missing `myapp.urls` module.
- Successfully ran the Django development server.
- Verified the root request returned HTTP `200`.
- Successfully rendered `Welcome to Little Lemon!` in the browser.

### Backend Connection

`Client → Request → Project URLs → App URLs → View → HttpResponse → Client`

### Reflection

This exercise helped reinforce that creating a Django view is only one part of the request flow. The project URL configuration must route the request into the application's URL configuration, which then connects the URL to the correct view. Troubleshooting the missing `myapp.urls` file made the relationship between project-level routing, app-level routing, and views much clearer. 

## 2026-08-13

### Django Web Framework — Module 2

- Completed the Views section.
- Completed the Views knowledge check.
- First attempt: 20%
- Second attempt: 80% — Passed
- Reviewed how Django views receive requests and return responses.
- Reviewed how views connect to URL routing.
- Organized my Views notes in the Module 2 notes folder.
- Next: Begin the Requests and URLs section. 
## 2026-08-24

### Django Web Framework — Module 2

- Completed the Mapping URLs with Params exercise.
- Built and tested dynamic URL parameters using `<str:drink_name>`.
- Connected URL parameters to the `drinks` view and dictionary lookup.
- Tested `mocha`, `tea`, and `lemonade` successfully with HTTP 200 responses.
- Tested an invalid `water` parameter and observed the expected `KeyError`.
- Compared my implementation with the Meta solution.
- Completed the Mapping URLs with Params self-review.
- First attempt: 33%
- Second attempt: 66%
- Third attempt: 100% — Passed
- Next: Continue Django Web Framework Module 2 on 2026-08-25.

## 2026-08-26

### Django Web Framework — Module 2

- Completed the Requests and URLs knowledge check.
- First attempt: 0%.
- Second attempt: 80% — Passed.
- Reviewed HTTP requests, responses, URL routing, and parameters.
- Reinforced how Django connects URLs to views through the request/response flow.
- Next: Continue to the next section of Module 2.

## 2026-08-30

### Django Web Framework — Module 2

- Completed the Little Lemon URL mapping project.
- Connected the project-level `urls.py` to the `littlemon` app using `include()`.
- Created separate view functions for home, about, menu, and booking.
- Used `HttpResponse` to verify each view returned the expected response.
- Debugged URL routing, syntax, and view attribute errors.
- Tested `/about/`, `/menu/`, and `/booking/` successfully in the browser.
- Reinforced the Django request flow: URL request → project URLs → app URLs → view → response.
- Project completed and ready to commit.

## 2026-08-30

### Django Web Framework — Module 2

- Completed the Little Lemon URL mapping project.
- Connected project-level URLs to the `littlemon` app and tested the routes in the browser.
- Completed the Creating URLs and Mapping to Views self-review.
- First attempt: 33.33%.
- Second attempt: 66.66%.
- Third attempt: 100% — Passed.
- Completed the Error Handling lesson.
- Reinforced how project URLs, app URLs, views, requests, and responses work together.
- Noticed that debugging this project took days rather than weeks as the relationship between Django's moving parts is becoming easier to trace.
- Next: Continue Django Web Framework — Module 2.  

## 2026-09-04

### Django Web Framework — Module 2: Views

- Completed and organized notes for Creating URLs and Views.
- Completed the Handle Errors in Views knowledge check: 80% on the first attempt.
- Completed the Module 2 Views summary.
- Completed the Module 2 Views quiz.
- First attempt: 50%.
- Second attempt: 90% — Passed.
- Reinforced URL routing, views, error handling, URL namespacing, and class-based views.
- Completed Module 2: Views.
- Next: Begin Module 3.

## 2026-09-08

### Django Web Framework — Module 3: Models and Migrations

- Began working with Django models and migrations locally.
- Created the `Drinks` model with `drink_name` and `price` fields.
- Registered the `Drinks` model with Django Admin.
- Troubleshot why Django was not detecting changes and found that `myapp` needed to be added to `INSTALLED_APPS`.
- Fixed the model inheritance from `models` to `models.Model`.
- Successfully ran `makemigrations` and generated `0001_initial.py`.
- Successfully applied the migration to the SQLite database.
- Compared the local migration workflow with the Coursera browser environment.
- Learned that Django detects model changes by comparing the current model state against existing migration history.

## 2026-09-12

### Django Web Framework — Module 3: Models

- Completed the Models and Migrations self-review: 100%.
- Completed Models using Foreign Keys.
- Practiced identifying one-to-many relationships between Django models.
- Connected Django `ForeignKey()` syntax to primary key / foreign key relationships from SQL.
- Bypassed the duplicate browser-based Models and Migrations lab after completing the same migration workflow locally.
- Reinforced the workflow: Model change → `makemigrations` → migration file → `migrate` → database. 

## 2026-09-13

### Django Web Framework — Module 3: Models using Foreign Keys

- Completed the Models using Foreign Keys exercise locally.
- Created the `DrinksCategory` model and connected it to the `Drinks` model using `ForeignKey`.
- Used `models.PROTECT` and `default=None` with the foreign key.
- Registered both models with Django Admin.
- Ran `makemigrations` and generated the new migration for `DrinksCategory` and the foreign key relationship.
- Successfully applied the migration to SQLite.
- Used the Django shell to import the models, create a `DrinksCategory` object, and save it to the database.
- Debugged an import error caused by a model-name mismatch (`DrinkCategory` vs `DrinksCategory`).
- Completed the Models using Foreign Keys self-review:
  - Attempt 1: 66.66%
  - Attempt 2: 66.66%
  - Attempt 3: 100%
- Reinforced the relationship:

  Model → ForeignKey → Migration → Database → ORM/Django Shell

## 2026-09-17

### Models & Migrations — Knowledge Check

- Completed the Models & Migrations knowledge check.
- Attempt 1: 20%
- Attempt 2: 40%
- Attempt 3: 60%
- Attempt 4: 80% — Passed
- Reinforced understanding of Django models, migrations, ORM, and model relationships.
- Improved through reviewing incorrect answers and retrying until reaching the passing grade.

## 2026-10-12

### Django Web Framework — Module 3: Working with Forms

- Continued the Working with Forms exercise in the Meta Back-End Developer Certificate.
- Created the `Booking` model and corrected errors identified through Django tracebacks.
- Generated and applied migration `0003_booking`.
- Created `BookingForm` using Django's `ModelForm`.
- Connected `views.py`, `urls.py`, and `booking.html`.
- Implemented a booking form using HTML, Django template syntax, and CSRF protection.
- Successfully ran the Django development server and accessed `/booking/`.
- Submitted test reservations using POST and verified the records in SQLite Viewer.
- Tested required fields, single-character names, browser refreshes, and negative guest counts.
- Identified two issues: negative guest counts being accepted and duplicate records from repeated submissions.
- Reinforced understanding of the workflow:

  **Browser → URL → View → Form → Model → SQLite Database**

**Status:** Working Forms exercise implemented and tested locally.

**Next session — 2026-10-13:**
- Compare my implementation with Meta's provided solution.
- Review differences and document corrections.
- Investigate model validation and duplicate-submission prevention.

## 2026-10-14

### Django Web Framework — Module 3: Working with Forms

- Completed the **Self Review: Working with Forms** practice assignment.
- Achieved a final grade of **100%**, after multiple attempts.
- Reviewed incorrect answers and repeated the assessment to reinforce understanding.
- Reinforced knowledge of Django forms, `ModelForm`, model integration, and form handling.
- Connected the assessment concepts to the booking form implemented and tested locally on 2026-10-12.
- 

**Status:** Self-review completed — 100%.

**Next:** Continue with the *Knowledge Check: Model and Forms* and review any remaining Module 3 material.

## 2026-10-15

### Django Web Framework — Module 3: Knowledge Check — Model and Forms

- Completed the **Knowledge Check: Model and Forms**.
- Attempt 1: **40%**
- Attempt 2: **100% — Passed**
- Reviewed incorrect answers and reinforced understanding of Django models and forms.
- Connected the knowledge check to the practical `Booking` model and `BookingForm` exercise completed on 2026-10-12.

**Status:** Knowledge check completed — 100%.

**Next:** Continue with the remaining Django Web Framework course material.

## 2026-10-17

### Django Web Framework — Module 3: Models and Forms

- Completed the Models and Forms subsection.
- Consolidated six pages of handwritten notes into `notes/module-3-models/models-and-forms.md`.
- Reviewed Django forms, field types, validation, `cleaned_data`, and `ModelForm`.
- Reinforced understanding of models, migrations, ORM, and database relationships.
- Connected the concepts to the completed Booking Form exercise.
- Documented practical lessons involving validation, negative guest counts, and duplicate submissions.
- Created a permanent Markdown reference for future backend projects.

**Status:** Models and Forms subsection completed.

**Next:** Continue with Django Admin.

### 2026-10-24 — Django Admin Lab

**Course:** Django Web Framework  
**Module:** Models and Forms — Django Admin  
**Session:** 7:30 AM – 10:30 AM (3 hours)

**Completed:**
- Completed the Using Django Admin exercise.
- Created the `Employees` model and database migration.
- Registered the model in Django Admin.
- Created the `jason_chef` user and assigned permissions.
- Reviewed and updated `.gitignore` to exclude local database and environment files.
- Committed and pushed changes to GitHub (`f2bba24`).
- Verified a clean Git working tree.

**Reflection:**

Gained a better understanding of how Django Admin manages models, users, and permissions. Practiced protecting local files through `.gitignore` and reviewing changes before committing.

### 2026-10-25 — Django Admin: Self-Review and Knowledge Check

**Course:** Django Web Framework  
**Module:** Models and Forms — Django Admin

**Completed:**
- Completed Self-Review: Using Django Admin.
  - Attempt 1: 33.33%
  - Attempt 2: 66.66%
  - Attempt 3: 100%
- Completed Knowledge Check: Admin.
  - Attempt 1: 80%
- Reviewed the official Django Admin lab solution and compared it against my implementation from October 24.

**Reflection:**

Improved my understanding of Django Admin, model registration, user management, and permissions. The self-review required multiple attempts, but each attempt helped reinforce the concepts. Achieved 80% on the knowledge check on the first attempt.

**Next:** Continue into the next section of the Django Web Framework course.

## 2026-10-27 — Django Database Configuration: MySQL Setup

**Course:** Meta Back-End Developer Professional Certificate  
**Module:** Django Web Framework — Module 3  
**Section:** Database Configuration

### Completed
- Installed and configured MySQL Server 8.0.46.
- Connected successfully to the local MySQL server using MySQL Workbench.
- Verified the server version using `SELECT VERSION();`.
- Created a new database named `mydatabase`.
- Confirmed the database exists using `SHOW DATABASES;`.
- Activated the Django project's Python virtual environment.
- Verified that pip uses the correct virtual environment.
- Successfully installed `mysqlclient` 2.3.0.
- Located the `DATABASES` dictionary in Django's `settings.py`.
- Confirmed that `.gitignore` excludes `.env` files and the virtual environment.
- Reviewed the Meta course reading on configuring a MySQL connection.

### Technical Understanding

MySQL is a separate database server, unlike SQLite, which stores data in a local database file.

Django communicates with MySQL through a database driver:

**Django → mysqlclient → MySQL Server → Database**

The `DATABASES` dictionary in `settings.py` determines which database Django connects to.

### Current Status

MySQL is installed and the database has been created successfully.

Django is still configured to use SQLite. The MySQL connection and migrations have not yet been completed.

### Next Session — 2026-10-28

- Watch *Setting up a MySQL connection*.
- Prepare the MySQL connection configuration in Django.
- Keep database credentials out of GitHub.
- Begin *Exercise: Connecting to a Database*.
- Test the connection before running migrations.

### Reflection

Today I moved beyond working with SQLite and began setting up a separate relational database server for Django.

I successfully configured MySQL, created a database, and installed the Python driver. This helps me understand how backend applications communicate with database servers.

**Progress:** MySQL environment ready; Django connection pending.

### 2026-10-31 — Django Database Configuration

**Status:** Completed

**Accomplishments:**
- Resolved MySQL Error 1045 (authentication failure).
- Successfully authenticated using `django_user`.
- Verified access to the `feedback` database.
- Connected Django to MySQL using environment-based credentials.
- Executed `python manage.py migrate` successfully.
- Verified applied migrations using `python manage.py showmigrations`.

**Key Takeaways:**
- Understood how Django connects to a MySQL database.
- Learned the difference between SQL syntax errors and authentication errors.
- Gained hands-on experience troubleshooting database connections.
- Observed how Django migrations create and manage database structures.

**Reflection:**
Successfully configured Django to communicate with MySQL after troubleshooting authentication issues. This exercise strengthened my understanding of backend architecture, database persistence, and framework configuration.

**Next Step:** Continue to the next Meta Django lesson or exercise.

### 2026-11-01 — Database Configuration: Self-Review & Knowledge Check

**Status:** Completed

**Self-Review: Connecting to a Database**
- Attempt 1: 66.66%
- Attempt 2: 100% — Passed

**Knowledge Check: Database Configuration**
- Attempt 1: 60%
- Attempt 2: 60%
- Attempt 3: 100% — Passed

**Accomplishments:**
- Reviewed the Django–MySQL database connection exercise.
- Compared my working `mysqlproject` configuration with Meta's reference solution.
- Reinforced my understanding of Django database settings, MySQL authentication, and migrations.
- Successfully completed both assessments with 100%.

**Reflection:**
Continued reinforcing my understanding of Django database configuration following the successful MySQL connection and migrations on October 31. Improved my assessment scores through repeated attempts and review.

**Next Step:** Continue to the next section of the Meta Django Web Framework course.

### 2026-11-02 — Module 3: Models

**Status:** Module quiz passed

**Module Quiz: Models**
- Attempt 1: 40%
- Attempt 2: 80% — Passed (minimum required: 80%)

**Accomplishments:**
- Completed the Module 3: Models graded assessment.
- Improved my score from 40% to 80% on the second attempt.
- Revisited Django model concepts and database configuration through the assessment.
- Reached the passing requirement for the module quiz.

**Reflection:**
Made progress in understanding Django models and their role in backend development. The second attempt showed improvement and helped identify areas to continue reviewing.

**Next Step:**
Review any incorrect answers and proceed to Module 4: Templates.
### 2026-11-10 — Module 4: Django Templates

**Completed:**
- Created `about.html` and `menu.html` for the Little Lemon Django application.
- Configured Django views and URL routing to render HTML templates.
- Used Python dictionaries to pass data from views into templates.
- Displayed restaurant information and three menu items using Django template variables.
- Tested `/about/` and `/menu/` locally and confirmed both pages rendered successfully.

**Troubleshooting:**
- Corrected Python dictionary syntax and template variable references.
- Verified that Django returned HTTP 200 responses.
- Updated HTML headings and browser page titles.

**Reflection:**

Improved my understanding of how Django connects Python views to HTML templates. Practiced passing dictionary data through `render()` and displaying it in the browser.

**Next step:**

Continue the Meta Back-End Developer Certificate on 2026-11-11.

### 2026-11-12 — Module 4: Templates — Self-Review and Knowledge Check

**Completed:**
- Self-review: Creating Templates — First attempt: 66.66% → Second attempt: 100%.
- Knowledge Check: Templates — First attempt: 20% → Second attempt: 80%.
- Reviewed Django templates, context dictionaries, and static files.
- Reinforced understanding of how Django views pass dynamic data into HTML templates.

**Reflection:**

Improved my understanding of Django's separation of concerns between views, templates, and data. Reviewing incorrect answers and revisiting concepts helped strengthen my understanding.

**Next step:**

Review remaining Module 4 material and continue with the next Meta Back-End Developer lesson.

### 2026-11-14 — Module 4: Django Template Language (DTL)

**Completed:**
- Watched *Working with Template Language*.
- Completed *Template Language and Variable Interpolation* reading.
- Reviewed Django template variables, tags, and filters.
- Studied conditional tags, loops, and variable interpolation.
- Wrote TL;DR notes to reinforce understanding.

**Reflection:**
- Improved my understanding of how Django templates display dynamic data using context dictionaries.
- Learned how template tags control presentation logic and filters modify displayed values.

**Next Step:**
- Continue with *Dynamic Templates in Django* and *Mapping Model Objects to a Template*.

### 2026-11-22 — Django Dynamic Templates

**Course:** Meta Back-End Developer — Django Web Framework  
**Module:** Working with Templates  
**Exercise:** Creating Dynamic Templates

**Progress:**
- Verified the `Menu` model and its `name` and `price` fields.
- Used Django shell to inspect the database with `Menu.objects.all()`.
- Added a Coffee record using `Menu.objects.create()`.
- Confirmed the database returned the new record.
- Tested the `/route/` endpoint in the browser.
- Successfully rendered `Coffee : 5` using Django Template Language.
- Inspected the generated HTML through Chrome DevTools.
- Reviewed the exercise rubric against the local implementation.
- Explored how ORM queries, template loops, and database performance relate.
- Discussed limiting querysets and avoiding unnecessary database retrieval.

**Key concepts reinforced:**

Database → ORM → View → Context Dictionary → DTL → HTML Response

**Reflection:**

Successfully connected Django's ORM to a dynamic HTML template. Confirmed that database records can be displayed without hardcoding individual menu items into the template. Practiced inspecting both database queries and browser output to verify application behaviour.

**Status:** Core dynamic-template functionality working. Optional Django admin test and final rubric alignment remain.
### 2026-11-24 — Django Dynamic Templates Self-Review

- Completed the self-review assignment: Creating Dynamic Templates.
- Achieved **100% on the first attempt**.
- Reinforced understanding of context dictionaries, querysets, and conditional rendering in DTL.
- Confirmed understanding of the relationship between Django views, database records, and dynamic templates.

**Reflection:**

Building and testing the dynamic template project locally helped reinforce my understanding of Django's ORM, context dictionaries, and template rendering.

**Status:** Dynamic Templates section completed. Next topic: Template Inheritance.

## 2026-11-28

### Module 4 - Working with Templates

- Completed the Working with Template Inheritance lesson.
- Initialized `workingtemplatesproject` locally.
- Created and registered `myapp`.
- Configured `STATICFILES_DIRS` using `BASE_DIR`.
- Reinforced Python pathlib and portable path construction.
- Developed and refined pseudocode for four function-based views.
- Implemented Home, About, Book, and Menu views.
- Resolved template filename reference issues.
- Created the project-level templates directory.
- Created base.html and four child template files.
- Created partials/_header.html for reusable navigation.
- Configured template discovery in settings.py.
- Successfully passed Django system checks with zero issues.

### Reflection

Reinforced my understanding of Django views, template
discovery, Python path construction, and CLI navigation.
Applied previous knowledge from memory and refined my
implementation through pseudocode and troubleshooting.

### TODO - 2026-11-29

- Configure URL routing.
- Implement parent and child template inheritance.
- Implement the reusable header partial.
- Test and validate HTTP responses in the browser.
- Continue the Working with Templates exercise.

## 2026-11-29

### Progress
- Verified Git repository status and Django system configuration.
- Identified and created the missing application-level `urls.py` within `myapp` using Git Bash.
- Researched Django URL routing, named URL patterns, and the relationship between views and templates.
- Developed application-level URL routing pseudocode through WIP v1.3 using Notepad.
- Reinforced understanding of separation of concerns between project-level routing, application-level routing, views, and template discovery.

### TODO — 2026-11-30
- Review and refine URL endpoints and route names.
- Finalize application-level routing pseudocode.
- Translate pseudocode into Python.
- Connect project-level and application-level URL configurations.
- Run Django system checks and verify template rendering.

## 2026-12-01

### Progress
- Verified Git repository status and passed Django system check with zero issues.
- Reviewed application-level URL routing pseudocode.
- Reinforced the distinction between URL endpoints, view references, and route names.
- Translated pseudocode into Python implementation WIP v1.1 using Notepad.
- Corrected argument separation within path() calls.

### TODO — 2026-12-02
- Correct Python import statements.
- Correct list element separation and indentation.
- Finalize Python implementation in Notepad.
- Transfer implementation into myapp/urls.py.
- Continue with project-level URL routing.

## 2026-12-03

### Progress
- Resumed application-level URL routing implementation.
- Refined Python implementation from WIP v1.2 through v1.6 using Notepad.
- Corrected Python import syntax, list element separation, and indentation.
- Reinforced understanding of absolute and relative imports.
- Implemented four URL patterns within `myapp/urls.py`.
- Transferred finalized Python draft into VS Code with no reported editor problems.

### TODO — 2026-12-04
- Review project-level `urls.py`.
- Develop pseudocode for the `include()` connection.
- Connect project-level and application-level URL configurations.
- Run Django system checks.
- Test URL endpoints and verify template rendering.

## 2026-12-04

### Progress
- Verified Git repository status and Django system configuration.
- Reviewed application-level URL routing implementation v1.6.
- Developed project-level URL configuration WIP v1.1.
- Researched include(), URL prefixes, and application URLconf integration.
- Prepared WIP v1.2 for further refinement.

### TODO — 2026-12-05
- Research Django dotted module paths.
- Correct the include() argument and URL prefix.
- Finalize project-level URL configuration.
- Implement routing changes in VS Code.
- Run Django system checks.
- Test URL endpoints and template rendering.
- Stage and commit validated routing implementation.

## 2026-12-05

### Progress
- Researched Django URLconf, dotted module paths, and include().
- Reviewed previous Django projects for pattern recognition
  and reusable routing configurations.
- Refined project-level URL configuration from WIP v1.3
  to v1.6.
- Corrected the include() argument and URL prefix.
- Implemented project-level URL configuration in VS Code.
- Successfully connected project-level and application-level
  URL configurations.
- Passed Django system checks with no issues identified.
- Successfully launched the Django development server.
- Verified GET requests for /home/, /about/, /book/, and /menu/.
- Confirmed HTTP 200 responses for all four endpoints.
- Identified zero-byte response content requiring further
  investigation.
- Identified 18 pending database migrations.
- Successfully stopped the development server.

### TODO — 2026-12-06
- Review application-level views.py.
- Investigate zero-byte HTTP responses.
- Inspect HTML templates and template inheritance.
- Verify template rendering for all four endpoints.
- Review pending database migrations.
- Run Django system checks and retest endpoints.
- Stage and commit validated implementation.

## 2026-12-06

### Progress
- Reviewed project-level and application-level URL configurations.
- Executed Django system checks with no issues identified.
- Reviewed application-level views.py and template references.
- Identified empty HTML templates as the cause of zero-byte HTTP responses.
- Created the partials directory within the templates directory.
- Created the reusable _header.html template partial.
- Developed multiple pseudocode iterations for navigation links.
- Investigated Django Template Language (DTL) syntax.
- Identified differences between URL routing and template composition.
- Identified named URL resolution as an area requiring further research.

### TODO — 2026-12-07
- Research Django template include partials.
- Research Django template URL tags and named routes.
- Compare named routes against application-level urls.py.
- Refine _header.html pseudocode.
- Implement static content loading.
- Continue template inheritance implementation.
- Verify template rendering and navigation.
- Review pending database migrations.
- Stage and commit validated implementation.

## 2026-12-12

- Finalized the header partial implementation.
- Corrected HTML nesting and named URL references.
- Verified Django system configuration using
  py manage.py check (zero issues).
- Researched Django template inheritance and content blocks.
- Developed index.html pseudocode through WIP v1.3.
- Continued reinforcing DTL syntax and parent-child
  template relationships.
- Template rendering verification remains pending.

## 2026-12-13

### Progress
- Refined index.html through multiple pseudocode iterations.
- Implemented Django template inheritance using base.html.
- Separated parent and child template responsibilities.
- Integrated the reusable _header.html partial into base.html.
- Implemented DTL content blocks.
- Successfully rendered the home page.
- Verified rendered HTML using Chrome DevTools.
- Confirmed HTTP 200 response with 551 bytes of content.
- Identified a static image HTTP 404 for future troubleshooting.

### Concepts Reinforced
- Django Template Language (DTL)
- Template inheritance
- Parent and child templates
- Include tags and reusable partials
- Content block overriding
- Server-side rendering (SSR)
- Runtime verification

### Next Session - 2026-12-14
- Begin Step 9 of the rubric.
- Replicate template inheritance for About, Menu, and Book.
- Review Step 10 implementation.
- Complete Step 11 using the HTML main element.
- Verify navigation and troubleshoot static content.

### 2026-12-14

- Continued Step 9 of the Working Templates exercise.
- Drafted and refined about.html from v1.0 to v1.1.
- Implemented Django template inheritance.
- Verified shared navigation and page-specific content.
- Inspected generated HTML using browser page source.
- Confirmed GET /about/ returned HTTP 200 (577 bytes).
- Identified existing static asset 404 issue.

Next:
- Implement book.html and menu.html.
- Continue remaining rubric requirements.

## 2026-12-15 — Django Template Inheritance (Step 9)

### Completed
- Activated the virtual environment using a relative directory path.
- Resolved a virtual environment path navigation issue.
- Executed `py manage.py check` with no issues identified.
- Created and refined the `menu.html` WIP from v1.0 to v1.1.
- Corrected the parent template reference to `base.html`.
- Implemented template inheritance in VS Code.
- Verified the `/menu/` endpoint with an HTTP 200 response.
- Inspected the rendered HTML using Chrome DevTools.
- Confirmed shared navigation and page-specific content rendering.

### Key Takeaway
Child templates inherit the shared structure from `base.html` while providing their own page-specific content through the DTL content block.

### Next Steps
- Implement template inheritance for `book.html`.
- Complete Step 9 of the exercise rubric.
- Address the unresolved static logo HTTP 404 response.
- Continue final template verification.

## 2026-12-16

### Working with Templates - Step 9

- Drafted and refined book.html (WIP v1.2).
- Implemented template inheritance using base.html.
- Added page-specific Booking content.
- Successfully activated the virtual environment.
- Ran Django system checks with zero issues.
- Verified GET /book/ returned HTTP 200.
- Inspected rendered HTML using Chrome DevTools.
- Confirmed shared navigation and content block rendering.
- Completed Step 9 of the rubric.

### Next Steps

- Review Step 10: Template partial inclusion.
- Review Step 11: Content block placement.
- Perform final verification of all routes.
- Investigate outstanding static logo issue.

## 2026-12-19 — Working with Templates (Completed)

- Completed the Working with Templates exercise.
- Configured and verified static image assets within `myapp/static/img/`.
- Used Django's `findstatic` command to verify static asset discovery.
- Successfully implemented template inheritance using `base.html` and the reusable `_header.html` partial.
- Verified named URL resolution and navigation between Home, About, Book and Menu.
- Inspected rendered HTML using Chrome Developer Tools.
- Corrected page-specific content in `index.html`.
- Performed final runtime testing and confirmed HTTP 200 responses across all four application routes.
- Reinforced understanding of Django's request-response lifecycle, template inheritance and static asset delivery.

**Result:** Successfully implemented and verified a functional Django application with reusable templates and shared navigation.

### 2026-12-20

- Reviewed Meta's official Working with Templates solution.
- Compared my implementation against the official solution.
- Identified differences in static file organization and HTML structure.
- Confirmed architectural similarities in template inheritance,
  partial templates, named URL resolution, and views.
- Completed Self-review: Working with Templates.
  - Attempt 1: 66.66%
  - Attempt 2: 100%
- Completed Knowledge check: Working with Templates.
  - Attempt 1: 60%
  - Attempt 2: 100%
- Completed the Working with Templates subsection.

## 2026-12-25

- Completed the Module 4 Templates graded assessment.
- Achieved a passing grade of 90%.
- Consolidated handwritten debugging and testing notes.
- Documented Django generic class-based views.
- Reinforced connections between SQL, CRUD and Django ORM.
- Documented the backend request pipeline.
- Prepared for the Django restaurant final project.

## 2026-12-26

- Started Module 5: Course Summary and Graded Project Assessment.
- Completed the Django Web Framework course recap.
- Reviewed the final graded project assessment requirements.
- Identified the Menu and Menu Item pages as the primary development objectives.
- Initialized the final Django project directory.
- Established documentation files for research, architecture, and pseudocode.
- Collected existing starter templates for technical reference.
- Identified opportunities to reuse components from previous Django projects.
- Established a requirements-driven approach to backend development.
- Prepared for architecture planning and Python and DTL pseudocode.

## 2026-12-27 — Final Django Project Research

### Completed

- Completed the initial Little Lemon final project research documentation.
- Consolidated technical findings from `workingtemplatesproject` and `dynamictemplateproject`.
- Identified reusable Django architectural patterns and backend components.
- Documented all 12 initial research sections in `research.md`.
- Identified remaining technical knowledge gaps and research priorities.
- Established a foundation for architecture planning and Python and DTL pseudocode development.
- Committed and pushed 671 lines of research documentation to GitHub.
- Verified repository synchronization and a clean working tree.

### Next Steps

- Investigate the supplied Little Lemon starter project.
- Review existing configuration, models, views, URL patterns, templates, and static assets.
- Research dynamic URL routing and single-record retrieval.
- Update `research.md` with additional technical findings.
- Begin architecture planning before developing pseudocode.

### Reflection

Previous Django implementations provide a reusable technical foundation for the final assessment. The research phase supports a structured development approach that prioritizes understanding, architectural clarity, and incremental implementation.

## 2026-12-28 — Final Django Project: Starter Project Investigation

### Objective

Investigate the supplied Little Lemon Django starter project and establish a technical understanding of its existing architecture before beginning pseudocode development and implementation.

### Completed

- Reviewed the final assessment instructions and rubric.
- Examined the supplied project and application directory structure.
- Reviewed the existing `settings.py` configuration.
- Investigated project-level and application-level URL configurations.
- Reviewed existing views, models, forms, and administration components.
- Examined HTML templates, reusable partials, and static assets.
- Created local reference copies of supplied Python components for further analysis.
- Identified existing functionality and remaining implementation requirements.
- Identified a potential `NoReverseMatch` exception associated with the missing named menu URL.
- Documented technical findings in `docs/research.md`.

### Technical Understanding

- Project-level and application-level URL delegation.
- Relationships between views, models, forms, and templates.
- Database configuration and Django ORM integration.
- Template inheritance and reusable partials.
- Named URL resolution and static asset integration.
- Existing application dependencies and implementation requirements.

### Current Status

- Initial research: Completed.
- Starter project investigation: Completed.
- Technical documentation: Completed.
- Runtime verification: Pending.
- Architecture planning: Pending.
- Python pseudocode: Pending.
- DTL pseudocode: Pending.
- Implementation: Pending.
- Testing and debugging: Pending.

### Next Steps

- Perform baseline runtime verification.
- Begin documenting the application architecture in `docs/architecture.md`.
- Map the request-response lifecycle and database interactions.
- Develop Python and DTL pseudocode based on the assessment requirements.

### Reflection

Investigating the supplied starter project before implementation established a clearer understanding of the existing application and its architectural dependencies.

This approach reinforces the importance of codebase familiarization, requirements analysis, and technical documentation when working with an existing backend application. The findings will provide a foundation for architecture planning, pseudocode development, and incremental implementation.
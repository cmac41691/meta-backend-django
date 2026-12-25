# Debugging and Testing in Django

## Course Information

- Program: Meta Back-End Developer Professional Certificate
- Course: Django Web Framework
- Module 4: Templates
- Study period: 2026-12-20 to 2026-12-25
- Graded assessment: 90% (Passed)

---

## 1. Debugging Django Applications

Web applications consist of:

- Interlinked files
- Dependencies
- Application logic
- Database connections
- Templates and static resources

These components can introduce troubleshooting difficulties.

### Common Issues

- Missing or incorrectly configured views
- Incorrect template paths
- Missing import statements
- Inaccessible resources
- Incorrect URL configurations
- Syntax errors

### Debugging and Security

During local development:

    DEBUG = True

During production:

    DEBUG = False

Disabling DEBUG in production helps prevent sensitive
application information from being exposed to users.

CSRF tokens protect against Cross-Site Request Forgery.

Missing or invalid CSRF tokens can result in HTTP 403
responses when submitting forms.

---

## 2. Testing in Django

### Debugging

The process of identifying and resolving application
errors and bugs.

### Testing

The process of verifying application behaviour and
evaluating quality, reliability and correctness.

Testing can also be used to evaluate performance.

### Unit Testing

Unit testing isolates an individual function, class
or method to verify its expected behaviour.

### Testing Tools

| Tool | Purpose |
|---|---|
| unittest | Python standard testing library |
| django.test.TestCase | Django-specific testing with database support |
| pytest | Third-party Python testing framework |
| pytest-django | Plugin integrating pytest with Django |

### Basic Testing Model

    Input X
       |
       v
    Function F
       |
       v
    Actual Output Y
       |
       v
    Compare with Expected Output
       |
       v
    Pass / Fail / Error

### Test Results

- Pass: Actual behaviour matches expected behaviour.
- Fail: An assertion does not match the expected result.
- Error: An unexpected exception occurs during testing.

### Django Testing Structure

Django testing class:

    from django.test import TestCase

Small project:

    myapp/
        tests.py

Larger project:

    myapp/
        tests/
            __init__.py
            test_models.py
            test_views.py
            test_forms.py

### Running Django Tests

    py manage.py test

### Django System Check

    py manage.py check

The system check identifies common configuration
problems but does not replace automated testing.

---

## 3. Sub-classing Generic Views

### Generic Views

Generic views are built-in Django class-based views
that provide reusable functionality for common
backend operations.

Generic views:

- Use Python class inheritance.
- Extend existing functionality.
- Follow the DRY principle.
- Reduce repetitive application logic.
- Support common CRUD operations.

DRY: Don't Repeat Yourself.

---

## 4. Function-Based Views vs Class-Based Views

| Function-Based Views (FBV) | Class-Based Views (CBV) |
|---|---|
| Explicit code flow | More implicit code flow |
| Often easier to read initially | Can require more framework knowledge |
| Useful for specialized logic | Useful for reusable functionality |
| Conditional HTTP method handling | Separate HTTP method handlers |
| Reuse through functions and decorators | Reuse through inheritance and mixins |

Both approaches are valid depending on the
requirements of the application.

---

## 5. Types of Generic Views

| Generic View | Purpose | CRUD |
|---|---|---|
| TemplateView | Render a template | N/A |
| CreateView | Create a model instance | Create |
| ListView | Display multiple records | Read |
| DetailView | Display an individual record | Read |
| UpdateView | Modify an existing record | Update |
| DeleteView | Remove an existing record | Delete |

---

## 6. Sub-classing a Generic View

### views.py

    from django.views.generic.base import TemplateView

    class IndexView(TemplateView):
        template_name = "index.html"

### urls.py

    path("", IndexView.as_view(), name="index")

### as_view()

The as_view() method converts a class-based view
into a callable that Django's URL dispatcher
can use to handle HTTP requests.

---

## 7. Important Attributes and Syntax

| Keyword | Purpose |
|---|---|
| model | Specifies the model to process |
| template_name | Specifies the template to render |
| fields | Specifies editable model fields |
| success_url | Redirect destination after a successful operation |
| as_view() | Connects a class-based view to URL routing |
| <int:pk> | Captures an integer primary key |
| object | Individual model instance in template context |
| object_list | Collection of model instances in template context |

---

## 8. Default Template Naming Conventions

Example model: Employee

| Generic View | Default Template Filename |
|---|---|
| CreateView | employee_form.html |
| ListView | employee_list.html |
| DetailView | employee_detail.html |
| UpdateView | employee_form.html |
| DeleteView | employee_confirm_delete.html |

Django normally searches for these model-based
templates under the application's label.

Example:

    templates/myapp/employee_list.html

The template_name attribute can override the
default template naming convention.

---

## 9. Backend Request Pipeline

    Client HTTP Request
            |
            v
    Django URL Dispatcher
            |
            v
    Class-Based View (as_view())
            |
            v
    Application Logic
            |
            v
    Model / Database CRUD Operation
            |
            v
    Template Context
            |
            v
    Django Template Language (DTL)
            |
            v
    HTTP Response

Database operations and template rendering are
performed when required by the request.

Successful form submissions may return an HTTP
redirect instead of rendering a template directly.

---

## 10. Security and Form Handling

### GET

- Retrieve information.
- Display a form.
- Should not modify stored data.

### POST

- Submit form data.
- Process validated input.
- Perform database modifications when required.

### CSRF Protection

    {% csrf_token %}

Protects against Cross-Site Request Forgery when
used with Django's CSRF protection mechanisms.

### Delete Operations

DeleteView normally displays a confirmation page
through GET and performs deletion through POST.

---

## 11. SQL and Django Generic Views

| SQL Operation | Django Generic View |
|---|---|
| INSERT | CreateView |
| SELECT | ListView / DetailView |
| UPDATE | UpdateView |
| DELETE | DeleteView |

Django's ORM provides an abstraction between
Python application logic and database operations.

This connects relational database concepts with
Django's application architecture.

---

## 12. Backend Development Reflection

Debugging and testing contribute to application
quality and reliability.

Generic views demonstrate how Python inheritance,
HTTP request handling, database operations and
template rendering can work together.

These concepts reinforce the backend system model:

    Input -> Processing -> Storage -> Output

They also provide a foundation for developing
larger Django applications using reusable
components and maintainable application logic.

---

## Assessment Results

- Date: 2026-12-25
- Assessment: Module Quiz: Templates
- Required passing grade: 80%
- Final result: 90%
- Status: Passed
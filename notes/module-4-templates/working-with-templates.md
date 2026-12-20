# Working with Templates

## Overview

Django templates separate presentation from application logic.
The Django Template Language (DTL) allows developers to
generate dynamic HTML using data supplied by Django views.

Core concepts:

- Template variables
- Template tags
- Template filters
- Template comments
- Dynamic templates
- Mapping model objects to templates
- Template inheritance
- Partial templates
- Static assets

---

## 1. Django Template Language (DTL)

DTL is Django's default template language. It provides
a controlled way to display and format data without
placing application logic directly inside HTML.

Django also supports alternative template engines
such as Jinja2.

### Backend Flow

Client
    -> HTTP Request
    -> URL Configuration
    -> View
    -> Context Dictionary
    -> Template Engine
    -> Rendered HTML
    -> HTTP Response
    -> Browser

---

## 2. Template Variables

Template variables display data passed from a Django
view through a context dictionary.

Syntax:

```django
{{ variable }}
```

Example:

```django
{{ name }}
```

Dot notation can be used to access dictionary values
and object attributes.

```django
{{ person.name }}
```

### Connecting a View to a Template

```python
return render(request, 'index.html', context)
```

The render() function combines the request, template,
and context data to produce an HTTP response.

---

## 3. Template Tags

Template tags provide presentation-level logic
within a Django template.

Syntax:

```django
{% tag %}
```

Common template tags:

| Tag | Purpose |
|---|---|
| if | Conditional rendering |
| else | Alternative condition |
| endif | Ends a conditional block |
| for | Iterates over data |
| endfor | Ends a loop |
| block | Defines replaceable content |
| endblock | Ends a content block |
| include | Includes another template |
| extends | Inherits a parent template |
| comment | Creates a template comment |
| with | Defines a temporary variable |
| load | Loads a template tag library |
| url | Resolves a named URL |
| static | Resolves a static asset URL |

### Loop Variables

| Variable | Purpose |
|---|---|
| forloop.counter | Current iteration starting at 1 |
| forloop.revcounter | Remaining iterations including current |
| forloop.first | Checks for the first iteration |
| forloop.last | Checks for the last iteration |
| forloop.parentloop | Accesses the parent loop |

Template tags allow HTML to display dynamic content
using conditions, iteration, and reusable components.

---

## 4. Template Filters

Filters modify the presentation of a variable
without changing the original backend data.

Syntax:

```django
{{ variable|filter }}
```

Example:

```django
{{ name|upper }}
```

Filters can also accept arguments.

```django
{{ todays_date|date:"Y-m-d" }}
```

Common filters:

| Filter | Purpose |
|---|---|
| default | Provides a fallback value |
| join | Joins elements of a sequence |
| length | Returns the length of a value |
| first | Returns the first element |
| last | Returns the last element |
| lower | Converts text to lowercase |
| upper | Converts text to uppercase |
| title | Converts text to title case |
| wordcount | Returns the number of words |

---

## 5. Template Comments

Template comments are ignored by the Django
template engine and are not included in the
rendered HTML response.

Single-line comment:

```django
{# Optional note #}
```

Multiline comment:

```django
{% comment "Optional note" %}
    Template documentation
{% endcomment %}
```

---

## 6. Template Configuration

Django uses the TEMPLATES configuration inside
settings.py to locate and process templates.

Example:

```python
'DIRS': [BASE_DIR / 'templates'],
```

DIRS identifies additional directories where
Django should search for templates.

APP_DIRS allows Django to discover templates
inside installed applications when enabled.

---

## 7. Dynamic Templates in Django

Dynamic templates display data supplied by a view
instead of relying entirely on hardcoded HTML.

### Implementation Workflow

1. Create a function inside views.py.
2. Define data using a Python dictionary.
3. Pass the dictionary to the template using render().
4. Create the corresponding HTML template.
5. Configure template discovery in settings.py.
6. Register the application in INSTALLED_APPS.
7. Configure the URL pattern inside urls.py.
8. Start the Django development server.
9. Verify the rendered output in the browser.

### Pseudocode

    FUNCTION menu_display(request)

        SET menu_item TO dictionary
            name = "Turkish kebabs"

        RETURN render request, template, menu_item

    END FUNCTION

The template accesses the dictionary value
through a template variable.

```django
{{ name }}
```

When the context contains a collection of menu
items under the key menu, a template loop can
display each item.

```django
{% for item in menu %}
    <p>{{ item.name }}</p>
    <p>{{ item.price }}</p>
{% endfor %}
```

---

## 8. Mapping Model Objects to a Template

Django views can retrieve database records through
the Object-Relational Mapper (ORM) and pass them
to a template through a context dictionary.

### Backend Data Flow

Database
    -> Django ORM
    -> QuerySet
    -> View
    -> Context Dictionary
    -> Template
    -> HTML Response

### Model Structure

A menu model may contain:

- Name
- Price

The model defines the structure of the stored data.

The __str__() method provides a readable string
representation of a model instance.

### Retrieving Model Objects

```python
Menu.objects.all()
```

The all() method returns a QuerySet representing
all records associated with the model.

### Pseudocode

    FUNCTION menu_display(request)

        RETRIEVE all menu objects

        STORE QuerySet in context dictionary
            using the key "menu"

        RETURN render request, template, context

    END FUNCTION

### Conditional Rendering

```django
{% if menu %}
    {% for item in menu %}
        <p>{{ item.name }}: {{ item.price }}</p>
    {% endfor %}
{% else %}
    <p>No items to display.</p>
{% endif %}
```

The template displays database-backed content
without directly managing database queries.

---

## 9. Django Template Inheritance

Template inheritance allows multiple templates
to reuse a common parent template.

This follows the DRY principle:

Don't Repeat Yourself.

### Benefits

- Reduces duplicated HTML.
- Improves maintainability.
- Promotes reusable components.
- Provides consistent navigation.
- Separates shared and page-specific content.

### Template Architecture

    templates/
    |-- base.html
    |-- index.html
    |-- about.html
    |-- book.html
    |-- menu.html
    |
    `-- partials/
        `-- _header.html

### Parent Template

The parent template defines the shared structure
and replaceable content blocks.

```django
{% include "partials/_header.html" %}

{% block content %}
{% endblock %}
```

### Child Template

A child template inherits the parent structure
and overrides its content blocks.

The extends tag must be the first template tag.

```django
{% extends "base.html" %}

{% block content %}
    <h1>Home page</h1>
    <p>This is the Home page for Little Lemon.</p>
{% endblock %}
```

### Include vs. Extends

| Tag | Responsibility |
|---|---|
| include | Renders another template within the current template |
| extends | Inherits the structure of a parent template |
| block | Defines a section that child templates can override |

---

## 10. Partial Templates

Partial templates contain reusable HTML components.

Examples:

- Headers
- Footers
- Navigation
- Contact information
- Copyright information

A shared header can be included in base.html
and reused across multiple pages.

Updating the partial template updates its
rendered content across pages that include it.

---

## 11. Static Assets

Static assets are files that support the
presentation of a web application.

Examples:

- Images
- CSS
- JavaScript
- Icons

Django provides the static template tag
to generate URLs for static assets.

```django
{% load static %}

<img src="{% static 'img/logo.png' %}" />
```

Application-level static directory:

    myapp/
    `-- static/
        `-- img/
            |-- logo.png
            |-- logo_footer.png
            `-- favicon.ico

Django can discover application-level static
directories through its staticfiles finders.

STATICFILES_DIRS can be used to configure
additional static file directories.

---

## 12. Named URL Resolution

The Django url template tag resolves a named
URL pattern into its corresponding URL.

Example:

```django
{% url 'home' %}
```

The name must match the name declared
in the application's URL configuration.

This reduces reliance on hardcoded URL paths
and improves maintainability.

---

## 13. Practical Implementation

Project: workingtemplatesproject

Implemented:

- Project-level URL configuration
- Application-level URL configuration
- Function-based views
- Template inheritance
- Shared header partial
- Named URL resolution
- Static image integration
- Page-specific content blocks

### Runtime Verification

| Endpoint | HTTP Status | Result |
|---|---|---|
| /home/ | 200 | Successful |
| /about/ | 200 | Successful |
| /book/ | 200 | Successful |
| /menu/ | 200 | Successful |

Verified that all four pages rendered their
individual content while sharing the same
header, logo, and navigation.

---

## 14. Assessment Results

### Self-review: Working with Templates

- Attempt 1: 66.66%
- Attempt 2: 100%

### Knowledge Check: Working with Templates

- Attempt 1: 60%
- Attempt 2: 100%

---

## Reflection

Django templates demonstrate how the presentation
layer connects to backend application logic.

Template inheritance and partial templates reduce
duplication by separating shared components from
page-specific content.

Dynamic templates demonstrate how Python data
structures and database records can be passed
through views and rendered as HTML responses.

This subsection reinforced my understanding of
Django's Model-View-Template architecture and
the request-response lifecycle.

Status: Completed

Completed: 2026-12-20
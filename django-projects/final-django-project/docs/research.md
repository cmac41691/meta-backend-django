# Little Lemon — Final Django Project Research

## Research Date: 2026-12-27

## Research Objective
The objective of this research is to review previous Django
implementations and identify reusable components, architectural
patterns, and backend logic for the Little Lemon final assessment.

The research will support the development of the Menu page
and individual Menu Item page.
## 1. Previous Project References
- workingtemplatesproject
  - Django configuration
  - Project-level and application-level URL routing
  - Views and request handling
  - Template inheritance and partials
  - Static asset management

- dynamictemplateproject
  - Django models
  - ORM queries
  - Context dictionaries
  - Dynamic template rendering
  - DTL conditional statements and iteration

- Meta final assessment
  - Project requirements
  - Provided starter templates
  - Menu and Menu Item page requirements
## 2. Django Project Configuration
Source: `workingtemplatesproject/settings.py`

### BASE_DIR

- Establishes the root directory of the Django project.
- Provides a reference point for locating project resources.
- Used when configuring template and database paths.

### INSTALLED_APPS

- Registers applications with the Django framework.
- Allows Django to discover application models, templates,
  migrations, and static assets.
- The previous project registered `myapp`.
- The final assessment uses the `restaurant` application.

### TEMPLATES

- Configures the Django template engine.
- DIRS defines additional template search directories.
- APP_DIRS enables template discovery within installed applications.
- Supports template inheritance and dynamic content rendering.

### DATABASES

- Defines the database connection and database engine.
- The previous project used SQLite.
- Django ORM provides an interface between Python models
  and the database.
- Confirm the final project's database configuration.

### STATIC_URL

- Defines the URL prefix for serving static assets.
- Supports images, CSS, logos, and other static resources.

### Final Project Application

Review the supplied project configuration and adapt previously
learned configuration patterns where necessary rather than
copying the previous settings.py in its entirety.
## 3. Project-Level URL Routing
Source: `workingtemplatesproject/workingtemplatesproject/urls.py`

### Purpose

- Establishes the main URL entry point for the Django project.
- Directs incoming HTTP requests to the appropriate application.
- Provides access to the Django administration interface.

### Reusable Components

- `path()` defines URL patterns.
- `include()` delegates URL routing to an application.
- `urlpatterns` contains the registered URL patterns.
- An empty string path delegates requests without requiring
  an additional URL prefix.

### Previous Implementation

The workingtemplatesproject delegated application-level
routing to myapp.urls using include().

### Final Project Application

- Review the supplied Little Lemon project-level urls.py.
- Confirm routing to the restaurant application.
- Preserve access to the Django administration interface.
- Maintain separation between project-level and
  application-level URL routing.
## 4. Application-Level URL Routing
Source: `workingtemplatesproject/myapp/urls.py`

### Purpose

- Defines URL patterns specific to an application.
- Maps incoming URL requests to their corresponding views.
- Provides named URL patterns for reverse URL resolution.

### Reusable Components

- `path()` connects a URL pattern to a view function.
- `from . import views` imports application-level views.
- The `name` argument provides an identifier for URL reversal.
- DTL URL tags reference named URL patterns.

### Previous Implementation

The workingtemplatesproject contained four application-level
routes:

- Home
- About
- Book
- Menu

Each route was connected to a corresponding view function
responsible for rendering an HTML template.

### Final Project Application

- Review the supplied restaurant/urls.py.
- Preserve existing application routes.
- Establish routing for the Menu page.
- Establish dynamic routing for individual Menu Item pages.
- Research URL parameters and primary key identification.
- Ensure named URL patterns correspond with DTL URL tags.

### Implementation Consideration

The previous project used HTML filenames as URL names.
The final project should follow the naming conventions
provided by the assessment starter code.
## 5. Views and Request Handling
Sources:
- `workingtemplatesproject/myapp/views.py`
- `dynamictemplateproject/myapp/views.py`

### Purpose

- Receives incoming HTTP requests.
- Executes application-level logic.
- Interacts with Django models when data is required.
- Returns an HTTP response to the client.

### Reusable Components

- `render()` combines a template with optional context data
  and returns an HTTP response.
- View functions receive the request object.
- Models provide access to database records through the ORM.
- Context dictionaries transfer data from views to templates.

### Previous Implementation

The workingtemplatesproject used function-based views
to render individual HTML templates.

The dynamictemplateproject extended this approach by
retrieving Menu records through the Django ORM and
passing the results to a template through a context
dictionary.

### Final Project Application

- Review the supplied restaurant/views.py.
- Preserve existing functional views.
- Retrieve all menu records for the Menu page.
- Retrieve an individual menu record using its primary key.
- Pass retrieved data to the appropriate templates.
- Consider handling requests for nonexistent menu items.

### Implementation Consideration

Maintain separation between application logic, database
operations, and template presentation.

Adapt previous implementations to meet the final
assessment requirements.
## 6. Template Inheritance and Partials
Sources:
- `workingtemplatesproject/templates/base.html`
- `workingtemplatesproject/templates/partials/_header.html`
- `workingtemplatesproject/templates/menu.html`

### Purpose

- Establishes a reusable HTML document structure.
- Maintains consistency across application pages.
- Reduces duplication through template inheritance.
- Separates reusable interface components into partials.

### Reusable Components

- `{% extends %}` inherits a parent template.
- `{% block %}` defines an overridable content section.
- `{% endblock %}` closes a content block.
- `{% include %}` incorporates reusable template components.
- `{% load static %}` enables static template tags.
- `{% url %}` resolves named URL patterns.

### Previous Implementation

The workingtemplatesproject established a shared
base.html template containing a reusable header
and a content block.

Individual templates inherited the base template
while maintaining their own page-specific content.

The header partial provided consistent navigation
and access to static image assets.

### Final Project Application

- Review the supplied base.html template.
- Preserve existing header and footer partials.
- Maintain consistent navigation across application pages.
- Apply template inheritance to the Menu page.
- Apply template inheritance to the individual Menu Item page.
- Ensure named URL patterns correspond with DTL URL tags.

### Implementation Consideration

Reuse established template inheritance patterns
rather than duplicating HTML document structures.

Preserve the supplied frontend design while
concentrating on backend integration and dynamic
content rendering.
## 7. Static Asset Management
Sources:
- `workingtemplatesproject/myapp/static/img/`
- `workingtemplatesproject/workingtemplatesproject/settings.py`
- `workingtemplatesproject/templates/partials/_header.html`

### Purpose

- Organizes static resources required by the application.
- Provides access to images, stylesheets, and other assets.
- Separates static resources from application logic.
- Supports consistent presentation across templates.

### Reusable Components

- `STATIC_URL` defines the URL prefix for static resources.
- `{% load static %}` enables static template tags.
- `{% static %}` generates URLs for static resources.
- Application-level static directories organize reusable assets.

### Previous Implementation

The workingtemplatesproject maintained static image
resources within the application directory.

The static image directory contained:

- favicon.ico
- logo.png
- logo_footer.png

The header partial referenced the restaurant logo
through the Django static template tag.

The previous implementation successfully displayed
the restaurant logo across multiple application pages.

### Final Project Application

- Review the supplied static directory structure.
- Preserve existing restaurant images and stylesheets.
- Identify static assets associated with menu items.
- Confirm that image paths correspond with available assets.
- Verify static resource configuration.
- Test image rendering within the Menu Item page.

### Implementation Consideration

Reuse existing static asset management patterns
without unnecessarily restructuring the supplied project.

Confirm the relationship between menu records,
image filenames, and template rendering before
implementing dynamic menu item images.
## 8. Django Models
Source:`dynamictemplateproject/myapp/models.py`

### Purpose

- Defines the structure of application data.
- Represents database tables through Python classes.
- Establishes field types and data constraints.
- Provides an interface for database operations
  through the Django ORM.

### Reusable Components

- `models.Model` establishes a Django model class.
- `CharField` defines character-based data.
- `IntegerField` defines integer-based data.
- `max_length` establishes a character length constraint.
- `__str__()` provides a readable string representation
  of a model instance.
- Primary keys uniquely identify database records.
- Migrations synchronize model changes with the
  database schema when applied.

### Previous Implementation

The dynamictemplateproject implemented a Menu model
containing two explicitly defined fields:

- name
- price

The name field used CharField with a maximum length
of 200 characters.

The price field used IntegerField.

The model implemented the __str__() method to return
the name of an individual menu item.

Django also provides an automatic primary key when
one is not explicitly defined.

### Final Project Application

- Review the supplied restaurant/models.py.
- Identify the existing Menu model.
- Examine available model fields and data types.
- Identify the primary key used for individual records.
- Determine which fields are required by the Menu page.
- Determine which fields are required by the Menu Item page.
- Review existing migrations and database records.
- Preserve the supplied model structure unless changes
  are required by the assessment.

### Implementation Consideration

The Menu model establishes the relationship between
stored restaurant data and application-level logic.

The final project will require retrieving both
collections of menu records and individual records.

Confirm the supplied model structure before developing
Python pseudocode, ORM queries, and dynamic templates.
## 9. ORM Queries and Context
Sources:
- `dynamictemplateproject/myapp/models.py`
- `dynamictemplateproject/myapp/views.py`
- `dynamictemplateproject/myapp/templates/menu.html`

### Purpose

- Provides access to database records through Python.
- Retrieves application data using the Django ORM.
- Reduces the need to write raw SQL queries.
- Transfers retrieved data from views to templates
  through context dictionaries.

### Reusable Components

- `objects` provides access to the model manager.
- `all()` returns a QuerySet representing all records.
- `get()` retrieves a single matching record.
- `filter()` returns a QuerySet of matching records.
- `pk` references the primary key of a model instance.
- Context dictionaries associate variable names
  with data accessible within templates.
- `render()` combines context data with a template
  to produce an HTTP response.

### Previous Implementation

The dynamictemplateproject retrieved Menu records
using the Django ORM.

The retrieved QuerySet was assigned to a Python
variable named new_menu.

A context dictionary associated the key menu
with the retrieved QuerySet.

The context dictionary was passed to menu.html
through the render() function.

The template accessed the retrieved records
through Django Template Language.

### Final Project Application

- Review existing ORM queries within restaurant/views.py.
- Retrieve all menu records for the Menu page.
- Retrieve an individual menu record using its primary key.
- Establish appropriate context dictionaries.
- Ensure context keys correspond with template variables.
- Research single-record retrieval.
- Research handling nonexistent database records.
- Verify retrieved data against existing database records.

### Implementation Consideration

The Menu page requires access to a collection
of database records.

The individual Menu Item page requires access
to a specific database record.

Both pages depend on communication between
Django models, ORM queries, views, context
dictionaries, and templates.

Confirm the supplied assessment requirements
before selecting the final query implementation.
## 10. Dynamic Template Rendering (DTL)
Sources:
- `dynamictemplateproject/myapp/templates/menu.html`
- `dynamictemplateproject/myapp/views.py`
- `workingtemplatesproject/templates/base.html`
- `workingtemplatesproject/templates/menu.html`

### Purpose

- Displays application data within HTML templates.
- Generates dynamic content using context variables.
- Supports conditional rendering and iteration.
- Maintains separation between Python application
  logic and template presentation.
- Integrates dynamic content with template inheritance.

### Reusable Components

- `{{ variable }}` displays a context variable.
- `{{ object.field }}` accesses an object's field.
- `{% if %}` establishes conditional rendering.
- `{% else %}` provides alternative content.
- `{% endif %}` closes a conditional statement.
- `{% for %}` iterates through a collection.
- `{% endfor %}` closes an iteration block.
- `{% url %}` generates URLs using named URL patterns.
- `{% static %}` generates URLs for static assets.
- `{% extends %}` establishes template inheritance.

### Previous Implementation

The dynamictemplateproject received a QuerySet
through a context dictionary.

The menu.html template evaluated whether menu
records were available using a conditional statement.

A DTL for loop iterated through the available
menu records.

Each iteration displayed the name and price
of an individual menu item.

Alternative content was displayed when no menu
records were available.

The workingtemplatesproject demonstrated template
inheritance, shared navigation, and static asset
integration.

### Final Project Application

- Review the supplied Menu and Menu Item templates.
- Identify the required context variables.
- Render multiple menu records within the Menu page.
- Generate links to individual Menu Item pages.
- Research passing primary keys through DTL URL tags.
- Display individual menu item fields.
- Integrate associated menu item images.
- Preserve existing template inheritance.
- Consider conditional rendering for empty collections.
- Verify rendered content against database records.

### Implementation Consideration

The final project combines template inheritance
with database-driven content rendering.

Python views remain responsible for retrieving
and preparing application data.

Django Template Language remains responsible
for presenting the supplied data.

Confirm the provided template structure, model
fields, context variables, and named URL patterns
before developing DTL pseudocode.
## 11. Final Assessment Integration
### Purpose

- Consolidates research from previous Django projects.
- Identifies reusable architectural patterns.
- Connects previous implementations to the final
  assessment requirements.
- Establishes a foundation for architecture planning
  and pseudocode development.

### Previous Project Contributions

#### workingtemplatesproject

- Django project configuration.
- Project-level and application-level URL routing.
- Function-based views.
- Template inheritance.
- Reusable template partials.
- Named URL patterns.
- Static asset management.

#### dynamictemplateproject

- Django models.
- Database record retrieval.
- ORM queries.
- Context dictionaries.
- Dynamic template rendering.
- Conditional statements and iteration.

### Menu Page Integration

The Menu page will combine previously established
template inheritance patterns with database-driven
content rendering.

The application will retrieve a collection of menu
records and transfer the data to the appropriate
template through a context dictionary.

Each menu item will provide navigation to its
corresponding individual Menu Item page.

### Individual Menu Item Page Integration

The individual Menu Item page will extend the
previous implementation by introducing dynamic
URL parameters and single-record retrieval.

The application will identify the requested menu
item through its primary key, retrieve the
corresponding database record, and transfer the
required data to the appropriate template.

The template will present the individual menu
item information and associated static image.

### Integration Strategy

- Review the supplied assessment instructions.
- Examine the existing starter project.
- Identify completed and incomplete components.
- Preserve existing functional implementations.
- Identify reusable patterns from previous projects.
- Document the proposed application architecture.
- Develop Python and DTL pseudocode.
- Implement functionality incrementally.
- Test individual components and their integration.
- Verify the completed assessment requirements.

### Implementation Consideration

The final assessment should demonstrate the
integration of previously acquired Django
knowledge rather than introduce unnecessary
architectural complexity.

Existing implementations will serve as technical
references rather than complete solutions.

Final implementation decisions will be based
on the supplied starter code and assessment
requirements.
## 12. Further Research Required
### Purpose

- Identify remaining technical knowledge gaps.
- Establish research priorities before implementation.
- Reduce uncertainty during architecture planning
  and pseudocode development.

### Dynamic URL Routing

- Review previously studied URL parameters.
- Research integer path converters.
- Understand how primary keys are passed to views.
- Review named URL patterns with arguments.

### Single-Record Retrieval

- Research Django ORM single-record retrieval.
- Understand the difference between all(), get(),
  and filter().
- Research get_object_or_404().
- Understand exception handling for nonexistent
  database records.

### Dynamic Template Integration

- Research passing primary keys through DTL URL tags.
- Review dynamic generation of menu item links.
- Research dynamic static image paths.
- Confirm context variable and model field names.

### Starter Project Investigation

- Examine the supplied project directory structure.
- Review existing Django configuration.
- Examine existing models and migrations.
- Identify available database records.
- Review existing views and URL patterns.
- Examine supplied templates and static assets.
- Identify incomplete functionality.

### Testing and Verification

- Verify Django project configuration.
- Verify Menu page rendering.
- Verify individual Menu Item page rendering.
- Confirm database records correspond with
  displayed content.
- Test navigation between menu items.
- Test requests for nonexistent menu items.
- Verify static image rendering.
- Review the final assessment rubric.

### Research Resources

- Previous Django project implementations.
- Meta Django Web Framework course material.
- Official Django documentation.
- Final assessment instructions.
- Supplied starter project.

### Research Conclusion

Previous Django projects provide a technical
foundation for the Little Lemon final assessment.

The remaining research will concentrate on
dynamic URL routing, single-record retrieval,
dynamic template integration, and verification
of the supplied starter project.

The findings documented in research.md will
support the development of architecture.md
and pseudocode.md before implementation begins.

### Research Status

- Initial research documentation: Complete.
- Starter project investigation: Pending.
- Further technical research: Pending.
- Architecture planning: Pending.
- Pseudocode development: Pending.
- Implementation: Pending.

## Starter Project Investigation — 2026-12-28
### Investigation Objective

Investigate the supplied Little Lemon starter project to identify existing backend components, configuration settings, architectural dependencies, and remaining implementation requirements before developing Python and DTL pseudocode.

### 1. Project Structure

The supplied project contains an existing Django project named `littlelemon` and an application named `restaurant`.

The starter project provides:

- Project-level configuration.
- Application-level configuration.
- Existing models, views, and forms.
- URL routing configurations.
- HTML templates and reusable partials.
- Static assets, including CSS and images.
- Database migration infrastructure.

### 2. Project Configuration — settings.py

The existing configuration was reviewed to establish the application's operating environment.

**Technical findings:**

- The `restaurant` application is registered within `INSTALLED_APPS`.
- SQLite is configured as the default database engine.
- The database file is identified as `db.sqlite3`.
- Django's template engine is configured.
- Application-level template discovery is enabled through `APP_DIRS`.
- The `restaurant/templates` directory is explicitly configured.
- Static asset configuration is already supplied.
- Development debugging is enabled.
- The default primary key type is `BigAutoField`.

The existing configuration provides a foundation for further backend implementation.

### 3. Project-Level URL Configuration — littlelemon/urls.py

The project-level URL configuration contains two primary routing responsibilities:

- Routing administrative requests to Django's administration interface.
- Delegating application requests to `restaurant.urls` through an empty URL path prefix.

This demonstrates separation between project-level and application-level routing responsibilities.

### 4. Application-Level URL Configuration — restaurant/urls.py

The existing application URL configuration contains the following routes:

| URL | View | Named URL |
|---|---|---|
| `/` | `home` | `home` |
| `/about/` | `about` | `about` |
| `/book/` | `book` | `book` |

Additional URL configurations are required to support menu functionality and individual menu item retrieval.

### 5. Application Logic — views.py

The starter project contains three existing function-based views:

- `home()` — renders the home page.
- `about()` — renders the about page.
- `book()` — processes booking form requests and renders the booking page.

The booking view demonstrates:

- HTTP request method evaluation.
- POST data processing.
- Form validation.
- Database persistence.
- Context dictionary construction.
- Template rendering.

Additional views are required to support menu-related functionality.

### 6. Database Models — models.py

The existing `Booking` model contains the following fields:

| Attribute | Field Type | Constraint |
|---|---|---|
| `first_name` | CharField | Maximum length: 200 |
| `last_name` | CharField | Maximum length: 200 |
| `guest_number` | IntegerField | Integer value |
| `comment` | CharField | Maximum length: 1000 |

The model implements a string representation that returns the customer's first and last names.

The `Menu` model has not yet been implemented.

Further implementation will require model definition, migration generation, and database migration execution.

### 7. Form Processing — forms.py

The existing `BookingForm` inherits from Django's `ModelForm`.

Technical findings:

- The form is associated with the `Booking` model.
- All model fields are included through the form's metadata configuration.
- The booking view uses the form to process and validate submitted data.
- Valid submissions are persisted through Django's ORM.

This demonstrates integration between views, forms, models, and database storage.

### 8. Administration — admin.py

The supplied administration module imports Django's administrative functionality.

Model registration remains an implementation requirement for the Menu model.

The administration interface will provide a mechanism for managing menu records.

### 9. Templates and Reusable Partials

The following existing templates were identified:

- `base.html`
- `index.html`
- `about.html`
- `book.html`
- `partials/_header.html`
- `partials/_footer.html`

The header partial already contains static image loading and named URL references for navigation.

The footer partial is currently empty.

Additional menu templates and footer content are required by the assessment.

### 10. Static Assets

The starter project contains supplied static resources, including:

- CSS stylesheets.
- Restaurant images.
- Menu item images.
- Header and footer logos.
- Favicon.

These resources provide the existing presentation assets required for template integration.

### 11. Architectural Dependencies

The investigation identified the following relationships:

- Project URL configuration delegates requests to application URL configuration.
- Application URL configuration connects requests to views.
- Views interact with forms and models where required.
- Models communicate with the database through Django's ORM.
- Views provide context data to templates.
- Templates use reusable partials and static assets.

A potential routing dependency was identified within the header partial: the named `menu` URL is referenced before its corresponding route has been implemented.

This may result in a `NoReverseMatch` exception during template rendering until the required URL configuration is completed.

### 12. Remaining Implementation Requirements

- Define the Menu model.
- Register the Menu model with Django administration.
- Generate and apply database migrations.
- Implement menu collection retrieval.
- Implement individual menu item retrieval.
- Configure remaining URL patterns.
- Develop dynamic menu templates.
- Implement the footer partial.
- Integrate existing static assets.
- Perform debugging, testing, and functional verification.

### Investigation Status

- Starter project structure: Reviewed.
- Existing configuration: Reviewed.
- Python backend components: Reviewed.
- Templates and static assets: Identified.
- Implementation requirements: Identified.
- Runtime verification: Pending.
- Architecture planning: Pending.
- Python pseudocode: Pending.
- DTL pseudocode: Pending.
- Implementation: Pending.

### Conclusion

The starter project investigation established a technical understanding of the supplied application and identified the components requiring further development.

These findings will support architecture planning and pseudocode development before implementation begins.
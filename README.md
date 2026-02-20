# Automated Test Suite

![CI](https://github.com/PixelShinobi/automated-test-suite/actions/workflows/ci.yml/badge.svg)

A test automation framework covering API testing, UI testing, data validation, and CI/CD integration using Python, pytest, and Selenium.

## Tech Stack

| Tool | Purpose |
|------|---------|
| **Python 3.11** | Core language |
| **pytest** | Test framework and runner |
| **Selenium WebDriver** | Browser automation for UI tests |
| **Requests** | HTTP client for API tests |
| **Faker** | Randomized test data generation |
| **jsonschema** | JSON response schema validation |
| **pytest-html** | HTML test report generation |
| **GitHub Actions** | Continuous integration pipeline |

## Applications Under Test

- **API Tests (CRUD & Pagination)**: [jsonplaceholder.typicode.com](https://jsonplaceholder.typicode.com/) — REST API covering users, posts, and comments endpoints.
- **API Tests (Auth)**: [dummyjson.com](https://dummyjson.com/) — authentication endpoints with JWT login, token validation, and protected routes.
- **UI Tests**: [the-internet.herokuapp.com](https://the-internet.herokuapp.com/) — web application with login flows, forms, dynamic elements, and navigation.

## Project Structure

```
automated-test-suite/
├── tests/
│   ├── conftest.py                  # Shared fixtures (API clients, browser, page objects)
│   ├── api/
│   │   ├── test_users_crud.py       # GET/POST/PUT/PATCH/DELETE users
│   │   ├── test_auth.py             # Login, token validation, protected routes
│   │   ├── test_posts_crud.py       # CRUD for posts
│   │   ├── test_error_handling.py   # 400/401/404 error scenarios
│   │   └── test_pagination.py       # Pagination, filtering, nested resources
│   ├── ui/
│   │   ├── test_login_flow.py       # Valid/invalid login, logout
│   │   ├── test_form_submission.py  # Checkboxes, dropdowns, dynamic elements
│   │   └── test_navigation.py       # Page loading, links, titles
│   └── data_validation/
│       ├── test_schema_validation.py  # JSON schema conformance
│       └── test_data_integrity.py     # Field presence, types, constraints
├── pages/                           # Page Object Model
│   ├── base_page.py                 # Common Selenium interactions
│   ├── login_page.py                # Login page elements & actions
│   └── dashboard_page.py            # Secure area page after login
├── utils/
│   ├── api_client.py                # Reusable HTTP client wrapper
│   ├── test_data.py                 # Faker-based data generators
│   └── assertions.py                # Custom assertion helpers
├── .github/workflows/ci.yml        # GitHub Actions CI pipeline
├── pytest.ini                       # pytest configuration & markers
├── requirements.txt                 # Python dependencies
└── reports/                         # Generated HTML test reports
```

## Test Coverage (70 tests)

| Category | File | Tests | What It Covers |
|----------|------|-------|----------------|
| API | `test_users_crud.py` | 9 | List, get, create, update (PUT/PATCH), delete users |
| API | `test_auth.py` | 9 | Login success/failure, token validation, protected routes |
| API | `test_posts_crud.py` | 8 | Posts CRUD operations |
| API | `test_error_handling.py` | 7 | 404 responses, 400/401 auth errors |
| API | `test_pagination.py` | 6 | Pagination, filtering, nested resources |
| UI | `test_login_flow.py` | 6 | Valid login, invalid credentials, empty fields, logout |
| UI | `test_form_submission.py` | 6 | Checkbox toggle, dropdown select, add/remove elements |
| UI | `test_navigation.py` | 5 | Page titles, links, navigation between pages |
| Data | `test_schema_validation.py` | 5 | JSON schema conformance for users, posts, comments, auth |
| Data | `test_data_integrity.py` | 9 | Email format, ID types, uniqueness, geo coordinates |
| **Total** | | **70** | |

## Setup

### Prerequisites

- Python 3.9+
- Google Chrome (for UI tests)

### Installation

```bash
git clone https://github.com/PixelShinobi/automated-test-suite.git
cd automated-test-suite

python -m venv venv
source venv/bin/activate    # Linux/Mac
venv\Scripts\activate       # Windows

pip install -r requirements.txt
```

## Running Tests

```bash
# Run all tests
pytest

# API tests only
pytest tests/api/ -m api

# UI tests only
pytest tests/ui/ -m ui

# Smoke tests only
pytest -m smoke

# Data validation tests only
pytest tests/data_validation/

# Run a specific test file
pytest tests/api/test_auth.py -v

# Generate HTML report
pytest --html=reports/report.html --self-contained-html
```

## Sample Output

```
tests/api/test_auth.py::TestLogin::test_login_with_valid_credentials_returns_token PASSED
tests/api/test_auth.py::TestTokenValidation::test_access_protected_route_with_valid_token PASSED
tests/api/test_users_crud.py::TestListUsers::test_list_users_returns_all_users PASSED
tests/api/test_pagination.py::TestPagination::test_pagination_returns_different_slices PASSED
tests/ui/test_login_flow.py::TestLoginFlow::test_login_with_valid_credentials_redirects_to_secure PASSED
tests/data_validation/test_schema_validation.py::TestSchemaValidation::test_single_user_response_matches_schema PASSED
...
70 passed in 71.09s
```

## CI/CD

The GitHub Actions workflow runs automatically on every push and pull request to `main`:

- **API & Data Validation Tests** — runs without a browser for fast feedback.
- **UI Tests** — installs Chrome and runs Selenium tests in headless mode.

Test reports are uploaded as build artifacts and can be downloaded from the Actions tab.

## Architecture & Patterns

- **Page Object Model** — UI tests use `pages/` classes to separate element locators from test logic, improving maintainability.
- **API Client Abstraction** — `utils/api_client.py` wraps `requests.Session` for consistent HTTP calls with automatic base URL handling.
- **Custom Assertions** — `utils/assertions.py` provides descriptive failure messages for faster debugging.
- **Data-Driven Testing** — `utils/test_data.py` uses Faker to generate randomized inputs, avoiding hardcoded test data.
- **Test Isolation** — every test is independent with no cross-test dependencies.
- **Pytest Markers** — tests are tagged (`@pytest.mark.api`, `@pytest.mark.ui`, `@pytest.mark.smoke`) for selective execution.
- **Schema Validation** — `jsonschema` validates API response structures against predefined contracts.

## License

MIT

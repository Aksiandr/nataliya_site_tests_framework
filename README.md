# nataliyahutsul.es production tests

Full production framework for routing, SEO, navigation, contact flows, content, UI, and basic accessibility.

## Automated production runs

GitHub Actions runs the complete suite through `.github/workflows/production-tests.yml`. It supports manual `workflow_dispatch` runs and the `production-deployed` repository-dispatch event sent by the website repository after a successful deployment.

The workflow uses the dispatch payload's `base_url` and `request_timeout`, defaulting to `https://nataliyahutsul.es` and 15 seconds. HTML and JUnit results are uploaded as the `production-test-reports` artifact even when tests fail.

The website repository must store a fine-grained personal access token as `TEST_REPO_DISPATCH_TOKEN`. Scope the token to `Aksiandr/nataliya_site_tests_framework` and grant **Contents: Read and write**. Do not add this token to the test repository.

## Setup

1. Open PowerShell.
2. Change to the project directory:

   ```powershell
   cd C:\Users\oksan\Documents\Codex\testing\nataliya_site_tests_framework
   ```

3. Create and activate a virtual environment:

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

4. Install the dependencies and Chromium:

   ```powershell
   python -m pip install --upgrade pip setuptools wheel
   pip install -r requirements.txt
   playwright install chromium
   ```

## Run the tests

```powershell
# All tests
pytest

# API, SEO, and content tests
pytest tests/api tests/content

# API only
pytest tests/api

# SEO only
pytest tests/seo

# Navigation
pytest tests/navigation

# Functionality
pytest tests/functionality

# UI tests
pytest tests/ui

# Accessibility
pytest tests/accessibility

# Marker selections
pytest -m smoke
pytest -m seo
pytest -m critical

# Parallel workers
pytest -n auto
```

Every pytest run generates a self-contained report at `reports/report.html`. Open that file in a browser after the run.

The local `.env` controls `BASE_URL` and `REQUEST_TIMEOUT`. Do not commit `.env`; both it and `reports/` are ignored. The default target is `https://nataliyahutsul.es`.

If Python 3.14 causes a dependency compatibility problem, install Python 3.13 and recreate the environment:

```powershell
py -3.13 -m venv .venv
```

## Quality

```powershell
ruff check .
```

Tests are organized by the object being validated and use names in the form `test_<object>_<expected_behavior>`. HTTP checks are preferred for markup and routing; Playwright is reserved for browser interaction and responsive UI behavior.

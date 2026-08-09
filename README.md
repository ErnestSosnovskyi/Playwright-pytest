# Automation Exercise Test Framework

## Table of Contents
- [Overview](#overview)
- [Tech Stack](#tech-stack)
- [Features](#features)
- [Project Structure](#project-structure)
- [Test Coverage](#test-coverage)
- [Running Tests](#running-tests)
- [Failure Screenshots](#failure-screenshots)
- [Continuous Integration](#continuous-integration)
- [Reporting](#reporting)
- [CI/CD](#cicd)
- [Author](#author)

---

## Overview

This project is an end-to-end UI automation framework built with **Python**, **Playwright**, and **Pytest** for testing the **Automation Exercise** website.

The framework follows the **Page Object Model (POM)** design pattern and includes automated reporting, parallel execution, CI/CD integration, failure screenshots, and Slack notifications.

---

## Tech Stack

* Python 3.12
* Playwright
* Pytest
* Pytest-Playwright
* Allure Report
* GitHub Actions
* Slack Notifications

---

## Features

* **Strict Page Object Model (POM)** architecture with fully encapsulated locators
* **Dynamic Waits & Network Interception** for robust, flaky-free execution
* **Advanced Ad-Blocking** via CSS injection and dynamic route aborting
* Cross-browser testing (Chromium & Firefox)
* Parallel test execution with `pytest-xdist`
* Automatic generation of unique test users
* Automatic screenshots on test failures
* Detailed Allure reporting
* GitHub Actions CI pipeline
* Automatic deployment of Allure Report to GitHub Pages
* Slack notifications after each test run

---

## Project Structure

```text
.
├── pages/                  # Page Object classes
├── tests/                  # Test cases
├── conftest.py             # Fixtures and pytest hooks
├── requirements.txt
└── .github/
    └── workflows/
        └── playwright.yml
```

---

## Test Coverage

The framework automates major user scenarios, including:

* User registration
* User login/logout
* Invalid login validation
* Contact Us form
* Product search
* Product details verification
* Shopping cart operations
* Checkout flow
* Product quantity validation
* Product reviews
* Brand and category filtering
* Newsletter subscription
* Invoice download
* Scroll functionality

A total of **26 end-to-end test cases** are implemented.

---

## Running Tests

Install dependencies:

```bash
pip install -r requirements.txt
playwright install
```

Run all tests:

```bash
pytest
```

Run tests in parallel:

```bash
pytest -n auto
```

Run specific browser:

```bash
pytest --browser chromium
```

Generate Allure results:

```bash
pytest --alluredir=allure-results
```

Open Allure report locally:

```bash
allure serve allure-results
```

---

## Failure Screenshots

A custom `pytest_runtest_makereport` hook automatically captures a full-page screenshot whenever a test fails.

The screenshot is attached directly to the Allure report, making failed test analysis much easier.

---

## Continuous Integration

The project uses **GitHub Actions** to automatically:

* install dependencies;
* install Playwright browsers;
* execute tests in Chromium and Firefox;
* generate an Allure Report;
* upload the report as a GitHub Actions artifact;
* deploy the report to GitHub Pages;
* send a Slack notification containing the report link.

The workflow runs automatically on every push and pull request targeting the `main` or `master` branches.

---

## Reporting

The project uses **Allure Report** to provide:

* execution history;
* passed/failed test statistics;
* execution timeline;
* detailed steps;
* attached screenshots for failed tests.

---

## CI/CD

The GitHub Actions workflow performs the following steps:

1. Checkout the repository.
2. Install Python dependencies.
3. Install Playwright browsers.
4. Execute tests in parallel.
5. Generate the Allure Report.
6. Upload the report as an artifact.
7. Publish the report to GitHub Pages.
8. Send a Slack notification with the report URL.

---

## Author

**Ernest Sosnovskyi**
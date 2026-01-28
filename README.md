Data Validator Project – CI with GitHub Actions
Overview

This repository contains a simple Python project for validating numeric data, along with automated tests and a Continuous Integration (CI) pipeline implemented using GitHub Actions.

The project was created according to the given instructions, with an emphasis on:

Automated testing using pytest

CI pipeline configuration using YAML

Detecting, analyzing, and fixing pipeline failures

Project Structure

The repository follows the required structure:

.
├── data_validator.py
├── test_data_validator.py
└── .github/
    └── workflows/
        └── ci.yml

Application Code

The file data_validator.py contains functions used for numeric validation.

Implemented Functions

is_positive(number)
Returns True if the number is greater than zero, otherwise False.

is_in_range(number, min_value, max_value)
Returns True if the number is within the given range (inclusive), otherwise False.

is_integer(value)
Returns True if the value is an integer, otherwise False.

Automated Testing

The file test_data_validator.py contains automated tests written with pytest.

The tests include:

Positive and negative test cases for each function

Edge case testing (zero, negative numbers, non-integer values)

At least one test that validates an expected failure

All tests were executed locally before pushing to GitHub.

To run tests locally:

pytest

Continuous Integration (CI)

The CI pipeline is defined in:

.github/workflows/ci.yml

Pipeline Behavior

Triggered on push and pull_request

Runs on ubuntu-latest

Uses official GitHub Actions

Installs Python and pytest

Executes all automated tests

❗ If any test fails, the entire pipeline fails.

Failure Analysis

As part of the assignment:

A deliberate change was introduced to cause a test failure

The failure was identified in the GitHub Actions Actions tab

The issue was fixed

The pipeline was restored to a successful state

Each step was committed separately to clearly show the failure and the fix.
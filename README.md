# Northstar Digital Banking

[![Continuous Integration](https://github.com/sabby08/northstar-digital-banking/actions/workflows/ci.yml/badge.svg)](https://github.com/sabby08/northstar-digital-banking/actions/workflows/ci.yml)

A reference implementation of developer-centric
application security and secure software delivery
using GitHub.

## Overview

Northstar Financial is a fictional financial services
organization. This repository contains a lightweight
transaction API designed to demonstrate a standardized,
developer-centric software security operating model.


## Architecture and Engineering Validation

- [Reference Architecture](ARCHITECTURE.md) — Design principles, architectural decisions, enterprise adoption strategy and success metrics.

- [Preparation and Validation Record](PREPARATION.md) — Implementation evidence, troubleshooting, validation boundaries and official product references.


## Objectives

- Integrate security into existing developer workflows.
- Automate functional and security validation.
- Establish consistent, risk-based governance.
- Accelerate remediation through responsible AI assistance.
- Demonstrate measurable customer value.

## Technology Stack

- Python
- Flask
- SQLite
- Pytest
- GitHub Actions (continuous integration)
- CodeQL (automated static analysis)
- Copilot Autofix (planned)

## API Endpoints

| Method | Endpoint                             | Description         |
| ------ | ------------------------------------ | ------------------- |
| GET    | /                                    | Service information |
| GET    | /health                              | Service health      |
| GET    | /api/transactions                    | List transactions   |
| GET    | /api/transactions?category=Groceries | Filter transactions |

## Local Development

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements-dev.txt
    python -m flask --app app run

## Automated Testing

    python -m pytest -v

## Implementation Status

- [x] Repository initialization
- [x] Transaction API implementation
- [x] Synthetic transaction database
- [x] Automated regression tests
- [x] Continuous integration
- [x] CodeQL integration
- [x] Initial CodeQL security baseline
- [x] Repository merge protection configured
- [x] Merge protection effectiveness validatedn
- [x] AI-assisted remediation validation

## Disclaimer

This is a synthetic reference implementation for
educational and architectural demonstration purposes.

All transactions and customer information are fictional.
The application is intended for local development only.

Production authentication, authorization, deployment,
and financial processing controls are outside its scope.

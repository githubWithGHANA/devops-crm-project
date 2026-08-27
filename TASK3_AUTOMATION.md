# Task 3 - Automate Local Project Setup

## Project

DevOps CRM / Twenty application.

## Environment

- OS: Ubuntu 26.04 LTS on WSL2
- Node.js: v24.19.0
- Yarn: 4.13.0
- Python: 3.14
- Docker: Used for the local Twenty server

## Manual Setup

1. Cloned the project repository.
2. Explored the project structure and documentation.
3. Checked `package.json` and identified the required Node.js and Yarn versions.
4. Installed project dependencies using:

```bash
yarn install
````

5. Started the local Twenty server using:

```bash
yarn twenty docker:start
```

6. The server started successfully on:

```text
http://localhost:2020
```

7. Verified that the Twenty application was accessible through the browser.

## Issue Faced

Initially, running:

```bash
yarn twenty dev
```

resulted in an authentication error because the CLI attempted to use the configured local remote.

The local Twenty server itself was already running successfully, so `yarn twenty dev` was not required for verifying the local application.

The automation was therefore designed to start the local Twenty server and verify its availability directly.

## Python Automation

Created `setup.py` to automate the local setup process.

The script:

* Verifies that it is running from the correct project directory.
* Checks required tools.
* Displays dependency versions.
* Installs project dependencies.
* Starts the local Twenty server.
* Checks the server status.
* Verifies that the application is reachable.
* Displays clear progress and error messages.
* Does not contain user-specific hard-coded paths.
* Does not use a shell script.

## Running the Automation

Execute:

```bash
python3 setup.py
```

Successful execution displays:

```text
SETUP COMPLETED SUCCESSFULLY
Twenty server: http://localhost:2020
```

## Result

The local Twenty application was successfully started and verified using the Python automation script.

## What I Learned

* Understood the basic structure of a Twenty application.
* Learned how the Twenty CLI manages local development.
* Learned how the local Twenty server and PostgreSQL are initialized.
* Learned how to automate development setup using Python.
* Learned subprocess execution and error handling in Python.
* Learned how to verify a local web service programmatically.

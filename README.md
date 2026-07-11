# HobbyMatch

A simple Flask web app that compares two people and verifies whether their hobbies match.

## Project Name

**HobbyMatch**

## Overview

This project lets users enter details for two people and checks whether they share the same hobbies. If the hobbies are identical, the app returns a match message.

## Features

- Web interface for entering details for two persons
- Server-side verification of hobby matching
- JSON-based AJAX request/response flow

## Project Structure

- `app.py` - Flask application and API endpoint
- `algo/verification.py` - Verification logic that compares hobbies
- `templates/index.html` - Frontend form and JavaScript interaction

## Requirements

- Python 3
- Flask

## Setup

1. Create and activate a virtual environment (optional but recommended):

```bash
python -m venv venv
venv\Scripts\activate
```

2. Install Flask:

```bash
pip install Flask
```

## Run the App

From the project root directory, run:

```bash
python app.py
```

Then open your browser at `http://127.0.0.1:5000/`.

## How to Use

1. Enter the name, age, gender, and hobbies for Person 1.
2. Enter the same details for Person 2.
3. Click the **Check** button.
4. The result will display whether the two people are a match based on hobbies.

## Notes

- The matching logic currently compares hobbies as exact text strings.
- Age and gender are collected but the current verification only uses hobbies.

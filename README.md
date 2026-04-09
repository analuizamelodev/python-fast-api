# Python FastAPI CRUD

A REST API built with FastAPI for managing items, following good practices for structure, validation, and database integration.

## Technologies Used
Python 3.x
FastAPI
Uvicorn
Pydantic
SQLAlchemy
## Features
Create items
List all items
Retrieve item by ID
Update items
Delete items
Data validation using Pydantic
Clean project structure (models, schemas, routes, database, CRUD)
## Project Structure

├── main.py          # Application entry point

├── models.py        # Database models (SQLAlchemy)

├── schemas.py       # Pydantic schemas

├── database.py      # Database configuration

├── crud.py          # CRUD operations

└── requirements.txt # Project dependencies

## How to Run the Project

1. Clone the repository

```
git clone https://github.com/analuizamelodev/python-fast-api.git
cd python-fast-api
```

2. Create a virtual environment
   
```
python -m venv venv
```

3. Activate the environment

Windows:

```
venv\Scripts\activate
```

Linux / macOS:

```
source venv/bin/activate
```

4. Install dependencies
   
```   
pip install -r requirements.txt
```

5. Run the server
   
```   
uvicorn main:app --reload
```

## API Access

API base URL: http://127.0.0.1:8000
Interactive documentation: http://127.0.0.1:8000/docs

## API Endpoints

POST /items - Create item

GET /items - List items

GET /items/{id} - Get item by ID

PUT /items/{id} - Update item

DELETE /items/{id} - Delete item

## About the Project

This project was developed to practice building REST APIs with FastAPI, focusing on:

<ul>
<li>Python type hints</li>
<li>Data validation</li>
<li>Clean architecture</li>
<li>Database integration with SQLAlchemy</li>
</ul>

## Author

Developed by Ana Luiza Melo GitHub: https://github.com/analuizamelodev

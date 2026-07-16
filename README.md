# URL-Shortener
A simple and efficient URL Shortener web application built using Flask, SQLite, and JavaScript (Fetch API).   It allows 
users to convert long URLs into short, shareable links and track usage.

# Features
 
 - Shorten long URLs
 
 - Track visit count
 
 - Redirect short URLs to original links
 
 - URL validation
 
 - Prevent duplicate entries

 - View all stored URLs via API

# Tech Stack

-Backend: Flask (Python)

-Database: SQLite (SQLAlchemy ORM)

-Frontend: HTML, CSS, JavaScript

-Libraries Used:
   
   - Flask
  
   - Flask-SQLAlchemy
 
   - validators
 
 # Project Structure 

 project/

│

├── app.py              

├── models.py         

├── utils.py            

├── database.db         

│

├── templates/

│   └── index.html      

│

└── README.md

# Installation & Setup

## 1. Clone the repository

 git clone https://github.com/Chirasaninagireddy/URL-Shortener.git

  cd url_shortener

## 2. Create Virtual Environment

   python -m venv venv

## 3. Activate Virtual Environment

On Windows:

  venv\Scripts\activate

On Mac:

  source venv/bin/activate

## 4. Install Dependencies

  pip install flask flask-sqlalchemy validators

## 5. Run the Application

 python app.py

Flask apps typically run on:

 http://127.0.0.1:5000/

## 6. Open in Browser

 http://127.0.0.1:5000/

# Database Setup

- The app uses SQLite

- Database file (database.db) is created automatically when you run the app

- No manual setup needed

# Requirements

Make sure you have:
  
  - Python 3.x installed
  
  - pip installed

  - Test Your API using the postman

# API Endpoints

## 1. Shorten URL

POST /shorten

Request Body:

{

  "url": "https://www.google.com"

}

Response:

 "short_url": "http://127.0.0.1:5000/MxpyX5"
## 2. Redirect
GEt/url
[
  {
   
    "long_url": "https://www.google.com",
    
    "short_code": "MxpyX5",
    
    "short_url": "http://127.0.0.1:5000/MxpyX5",
    
    "visit_count": 3,
    
    "created_at": "2026-07-16"
 }
]
# How It Works
- User enters a long URL
- Backend validates the URL
- Generates a unique short code
- Stores it in the database
- Returns a short URL
- When accessed, it redirects and increments visit count
# Error Handling
- Invalid URL → returns error message
- Missing input → returns error
- Short code not found → 404 response
- Server errors handled with try-catch
# Database Schema
| Field       | Type     | Description             |
| ----------- | -------- | ----------------------- |
| id          | Integer  | Primary key             |
| long_url    | String   | Original URL            |
| short_code  | String   | Unique short identifier |
| visit_count | Integer  | Number of visits        |
| created_at  | DateTime | Timestamp               |


Author: chirasani Nagi Reddy

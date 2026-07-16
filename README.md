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
# Running locally
- The project runs locally on the developer's machine using Flask's built-in development server.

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
# Database Design
- The application uses SQLite as the database and SQLAlchemy ORM for interaction.
# Assumptions Made
## 1. Valid URL Input
- It is assumed that users provide properly formatted URLs
- Invalid URLs are handled using validation checks
## 2. Unique Short Codes
- Each generated short code is assumed to be unique
- Collision chances are minimal due to random generation
## 3. No User Authentication
- The application assumes no login system
- All users can create and access shortened URLs freely
## 4. Database Simplicity
- SQLite is used assuming low to moderate data volume
- Not optimized for large-scale production use
## 5. No URL Expiry
- Shortened URLs are assumed to be permanent
- No expiration or deletion mechanism is implemented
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




# Additional Questions
1.what is HTTP?The browser sends a request to the server, and the server returns the webpage.
HTTP(Hyper Text Transfer Protocol) is used for communication between a web browser and web server.
2.Difference between GET and POST?
GET is used to fetch data, while POST is used to send data to the server.
3.What is JSON?
JSON (JavaScript Object Notation) is a light weight data format used to store and exchange data between client and server
4.What is an API?
API (Application Programming Interface) allows different software applications to communicate with each other.
5. What is a database?
A database is a system used to store, manage, and retrieve data efficiently.
example:
SQLite to store URLs.
6.SQL vs NoSQL?
SQL uses structured tables, while NoSQL uses flexible data formats
7.What happens when you type google.com into your browser?
The browser sends a request to the server, and the server returns the webpage.
8.What is Git and why is it used?
Git is a version control system used to track changes in code and collaborate with others.
9.What is the difference between authentication and authorization?
authentication means  it will verifies you where as authorization means it will tell you what you are allowed to access
10.What is a REST API?
A REST API is an API that follows REST principles and uses HTTP methods like GET, POST, PUT, DELETE.

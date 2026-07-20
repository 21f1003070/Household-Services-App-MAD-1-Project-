# Household Services App
## About

Household Services App is a multi-user application developed as part of Modern Application Development 1 course, made using Flask framework and SQLite Database. This app lets customers search, book service and professionals. The admin creates/edits/deletes services, approves professionals based on their service domains.

## Features

1. 3 Types of users: Admin, Customer, Professional
2. Role Based Access Control (RBAC) for authentication and authorization
3. Ability to search services based on name

## Functionalities
### Customer
1. Can search for services based on name
2. Can book a Service Request for Professional of their choice
3. Can close a Service Request with Review and Rating
4. Modify personal details and password

### Professionals
1. Can choose to accept/decline service requests from customers

### Admin
1. Can create/edit/delete various services
2. Can Block/Approve a Professional
3. Can see summary of all service requests
4. Summary Page with professionals and Service Requests history

## Tech Stack
### Backend:
- **Flask** - Lightweight web framework
- **SQLAlchemy** - ORM for database operations
- **SQLite** - Database

### Frontend:
- **HTML/CSS** - Frontend Markup and styling
- **Bootstrap** - Responsive UI Components

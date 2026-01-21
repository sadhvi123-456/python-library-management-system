# Library Management System

## Project Overview
The Library Management System is a console-based Python application
developed using Object-Oriented Programming (OOP) principles.
It provides a simple and efficient way to manage books, members,
and borrowing operations in a library environment.

## Learning Objectives
- Understand the fundamentals of Object-Oriented Programming
- Learn how to design and implement classes and objects
- Apply encapsulation and class relationships
- Implement file handling using JSON
- Build a structured, menu-driven application

## Key Features
- Add, update, and manage books
- Register and manage library members
- Borrow and return books with availability tracking
- Search books by title, author, or ISBN
- Limit the number of books borrowed per member
- Save and load library data using JSON files
- Simple and user-friendly menu interface

## Technologies Used
- Python
- Object-Oriented Programming (OOP)
- File Handling (JSON)
- Command-Line Interface (CLI)

## How to Run the Project
```bash
python -m library_system.main

## System Design and Architecture
The project follows an Object-Oriented design approach and is divided
into multiple classes:

### Book Class
- Represents a book in the library
- Stores book details such as title, author, ISBN, and availability
- Handles borrowing, returning, and overdue checking

### Member Class
- Represents a library member
- Stores member details and borrowed books
- Enforces borrowing limits

### Library Class
- Acts as the central controller
- Manages all books and members
- Handles borrowing, returning, searching, and data persistence

This modular design makes the code easy to understand, maintain,
and extend in the future.

---

# System Architecture

## Flow
Student / Staff
      |
      v
Menu (main.py)
      |
      v
Service (services.py)
      |
      v
Repository (repository.py)
      |
      v
SQLite Database

## Responsibilities
- Menu: Shows options and takes user input.
- Service: Applies business rules like FIFO and bill calculation.
- Repository: Saves and reads data from the database.
- SQLite: Stores menu items and orders permanently.


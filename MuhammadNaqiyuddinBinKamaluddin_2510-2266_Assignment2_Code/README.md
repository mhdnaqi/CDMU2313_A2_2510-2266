University Library Book Loan System

Student Information
- Name: Muhammad Naqiyuddin Bin Kamaluddin
- Student ID: 2510-2266
- Course: CDMU2313 – Basic Programming for Designer
- Assignment: Assignment 2 – Library Book Loan System

Project Description
This project is a menu driven University Library Book Loan System developed using Python.

The system allows users to display, search, borrow and return books. It also provides a loan summary and saves book records into a text file.

Files Included
- library_system_skeleton.py – Python program.
- books.txt – Book records containing book ID, title, author and status.

How to Run the Program
1. Make sure Python is installed.
2. Keep library_system_skeleton.py and books.txt in the same folder.
3. Open the project folder in Visual Studio Code.
4. Run the Python file.
5. Follow the menu displayed in the terminal.

Main Functions
1. search_book() – Searches for a book using its ID and returns the book's index. It ignores uppercase and lowercase differences.
2. borrow_book() – Checks whether a book exists and is available before changing its status to Borrowed.
3. return_book() – Checks whether a book exists and is borrowed before changing its status to Available.
4. save_books() – Saves all book records into books.txt in comma-separated format.
5. main() – Loads the book records, displays the menu, handles user choices and saves the records before exiting.

Menu Options
1. Display all books
2. Search for a book
3. Borrow a book
4. Return a book
5. Display loan summary
6. Save and exit
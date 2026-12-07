"""
CDMU 2313 BASIC PROGRAMMING
ASSIGNMENT 2 - SKELETON PROGRAM COMPLETION
UNIVERSITY LIBRARY BOOK LOAN SYSTEM

STUDENT NAME : Muhammad Naqiyuddin Bin Kamaluddin
STUDENT ID   : 2510-2266
SECTION      : ______________________________

INSTRUCTIONS
------------
This file is INCOMPLETE. Five sections are marked with:

        # ===== TODO 1 ===== ... # ===== END TODO 1 =====

Write your code between those markers. You must NOT change any code
outside the TODO markers, and you must NOT rename any function or
parameter. The data file books.txt must be in the same folder as this
program.

Each book record is stored as a list of four items:
        [ book_id, title, author, status ]
where status is either the text "Available" or the text "Borrowed".
"""

DATA_FILE = "books.txt"
AVAILABLE = "Available"
BORROWED = "Borrowed"


# ---------------------------------------------------------------------
# WORKED EXAMPLE 1 - provided for you. Study it before you begin.
# This function shows how a file is opened, read line by line, split
# into fields and stored in a list of records.
# ---------------------------------------------------------------------
def load_books(filename):
    """Read the data file and return a list of book records."""
    books = []
    try:
        infile = open(filename, "r")
        for line in infile:
            line = line.strip()
            if line != "":
                fields = line.split(",")
                books.append([fields[0], fields[1], fields[2], fields[3]])
        infile.close()
    except FileNotFoundError:
        print("ERROR: The file", filename, "was not found.")
    return books


# ---------------------------------------------------------------------
# WORKED EXAMPLE 2 - provided for you. Study the loop and the use of
# formatted output before you write your own functions.
# ---------------------------------------------------------------------
def display_books(books):
    """Display every book record in a formatted table."""
    if len(books) == 0:
        print("There are no books in the system.")
        return

    print()
    print("-" * 78)
    print("{:<8}{:<32}{:<26}{:<12}".format("ID", "TITLE", "AUTHOR", "STATUS"))
    print("-" * 78)
    for book in books:
        print("{:<8}{:<32}{:<26}{:<12}".format(book[0], book[1], book[2], book[3]))
    print("-" * 78)
    print("Total records:", len(books))
    print()


# ---------------------------------------------------------------------
# TODO 1 - SEARCH
# Complete the function below.
#
# It must search the list of books for a record whose book id matches
# the value of book_id, ignoring differences in upper and lower case.
# Return the POSITION (index) of the matching record if it is found.
# Return -1 if no matching record exists.
#
# Constructs required: loop, selection.
# ---------------------------------------------------------------------
def search_book(books, book_id):
    """Return the index of the book with the given id, or -1 if not found."""
    # ===== TODO 1 =====

    for i in range(len(books)):
        if books[i][0].upper() == book_id.upper():
            return i
     
    return -1 
    # ===== END TODO 1 =====


# ---------------------------------------------------------------------
# TODO 2 - BORROW
# Complete the function below.
#
# It must:
#   1. use search_book() to locate the record
#   2. if the book does not exist, display a suitable message
#   3. if the book exists but its status is already "Borrowed",
#      display a message telling the user it is on loan
#   4. otherwise change the status of that record to BORROWED and
#      display a confirmation message showing the book title
#
# Constructs required: selection, function call, list update.
# ---------------------------------------------------------------------
def borrow_book(books, book_id):
    """Mark the book with the given id as borrowed."""
    # ===== TODO 2 =====
    index = search_book(books, book_id)

    if index == -1 :
        print("Book not found.")

    elif books[index][3] == BORROWED:
        print("This book is already on loan.")

    else:
        books[index][3] = BORROWED
        print("Successfully Borrowed:", books[index][1])
    # ===== END TODO 2 =====


# ---------------------------------------------------------------------
# TODO 3 - RETURN
# Complete the function below.
#
# It must behave in the same way as borrow_book(), except that:
#   - a book that is already "Available" cannot be returned
#   - a successful return changes the status to AVAILABLE
#
# Constructs required: selection, function call, list update.
# ---------------------------------------------------------------------
def return_book(books, book_id):
    """Mark the book with the given id as returned."""
    # ===== TODO 3 =====
    index = search_book(books, book_id)

    if index == -1 :
        print("Book not found.")

    elif books[index][3] == AVAILABLE:
        print("This book is already available.")

    else:
        books[index][3] = AVAILABLE
        print("Successfully Returned:", books[index][1])

    # ===== END TODO 3 =====


# ---------------------------------------------------------------------
# TODO 4 - SAVE TO FILE
# Complete the function below.
#
# It must write every record in the books list back to the file named
# in filename, using exactly the same comma separated format as the
# original data file, with one record on each line. The file must be
# closed properly after writing.
#
# Constructs required: file handling, loop.
# ---------------------------------------------------------------------
def save_books(books, filename):
    """Write all book records back to the data file."""
    # ===== TODO 4 =====
    with open(filename, "w") as file:
        for book in books:
            file.write(f"{book[0]},{book[1]},{book[2]},{book[3]}\n")
    # ===== END TODO 4 =====

# ---------------------------------------------------------------------
# PROVIDED - do not change this function.
# ---------------------------------------------------------------------
def display_menu():
    print("=" * 46)
    print("      UNIVERSITY LIBRARY BOOK LOAN SYSTEM")
    print("=" * 46)
    print("  1. Display all books")
    print("  2. Search for a book")
    print("  3. Borrow a book")
    print("  4. Return a book")
    print("  5. Display loan summary")
    print("  6. Save and exit")
    print("=" * 46)


# ---------------------------------------------------------------------
# PROVIDED - do not change this function.
# ---------------------------------------------------------------------
def loan_summary(books):
    """Display how many books are available and how many are on loan."""
    available = 0
    borrowed = 0
    for book in books:
        if book[3] == AVAILABLE:
            available = available + 1
        else:
            borrowed = borrowed + 1
    print()
    print("LOAN SUMMARY")
    print("  Books available :", available)
    print("  Books on loan   :", borrowed)
    print("  Total books     :", len(books))
    print()


# ---------------------------------------------------------------------
# TODO 5 - MAIN PROGRAM
# Complete the main program below.
#
# It must:
#   1. load the book records from DATA_FILE into a list
#   2. repeatedly display the menu and read the user's choice
#   3. call the correct function for choices 1 to 5
#      (for choice 2, ask for a book id, call search_book() and display
#       either the matching record or a not found message)
#   4. for choice 6, save the records to DATA_FILE, display a farewell
#      message and stop the loop
#   5. display an error message for any invalid choice
#
# Constructs required: loop, selection, function calls.
# ---------------------------------------------------------------------
def main():
    # ===== TODO 5 =====
    books = load_books(DATA_FILE)
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            display_books(books)

        elif choice == "2":
            book_id = input("Enter the book ID to search: ")
            index = search_book(books, book_id)

            if index == -1:
                print("Book not found.")
            else:
                print("Book found:", books[index])

        elif choice == "3":
            book_id = input("Enter the book ID to borrow: ")
            borrow_book(books, book_id)

        elif choice == "4":
            book_id = input("Enter the book ID to return: ")
            return_book(books, book_id)

        elif choice == "5":
            loan_summary(books)

        elif choice == "6":
            save_books(books, DATA_FILE)
            print("Changes saved. Goodbye!")
            break

        else:
            print("Invalid choice. Please choose between 1 and 6.")

    # ===== END TODO 5 =====


# Program entry point - do not change.
main()

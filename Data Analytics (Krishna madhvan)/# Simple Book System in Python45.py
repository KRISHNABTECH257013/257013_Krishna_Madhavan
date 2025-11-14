# Simple Book System in Python

# Function to create and return the dictionary of books
def create_book_system():
    books = {
        1: {"title": "Akshit", "Grade": "A", "Marks": 85},
        2: {"title": "Ankita", "Grade": " B", "Marks": 80},
        3: {"title": "Rahul", "Grade": "A", "Marks": 89},
        4: {"title": "Arun", "Grade": "Grade", "Marks": 49},
        5: {"title": "Anjali", "Grade": "A", "Marks": 81}
    }
    return books

# Function to display all books
def display_books(books):
    print("Available Books:")
    for num, info in books.items():
        print(f"{num}. {info['title']} by {info['Grade']} ({info['Marks']})")

# Function to get book details by number
def get_book_by_number(books, number):
    if number in books:
        book = books[number]
        print("\nBook Details:")
        print(f"Title: {book['title']}")
        print(f"Grade: {book['grade']}")
        print(f"Marks: {book['marks']}")
    else:
        print("Invalid book number! Please try again.")

# Main program
def main():
    books = create_book_system()
    display_books(books)
    
    try:
        num = int(input("\nEnter the number of the book you want to see: "))
        get_book_by_number(books, num)
    except ValueError:
        print("Please enter a valid number.")

# Run the program
if __name__ == "__main__":
    main()

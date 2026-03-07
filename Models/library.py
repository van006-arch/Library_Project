import csv 
import os

BOOK_FILE = "data/books.csv"

class Library:
    def __init__(self):
        self.books = []
        self.load_book()

    def load_book(self):
        """Load books from csv file"""
        if not os.path.exists(BOOK_FILE):
            return
        
        with open(BOOK_FILE, "r", newline = "") as file:
            reader = csv.DictReader(file)
            self.books = list(reader)

    def save_books(self):
        """Save books to CSV file"""
        with open(BOOK_FILE, "w", newline = "") as file:
            fieldnames = ["id", "title", "category", "author", "status"]
            writer = csv.DictWriter(file, fieldnames = fieldnames)

            writer.writeheader()
            writer.writerows(self.books)

    def list_books(self):
        """Display all books"""
        if not self.books:
            print("No books available.")
            return
        print("\n-- Book List --")
        for book in self.books:
            print(f"{book['id']}"
                  f"{book['title']}"
                  f"{book['category']}"
                  f"{book['author']}"
                  f"{book['status']}"
                  )

    def add_book(self, title, category, author):
        """Add new book"""
        book_id = str(len(self.books) +1)

        new_book = {
            "id": book_id,
            "title": title,
            "category": category,
            "author": author,
            "status": "available"
        }

        self.books.append(new_book)
        self.save_books()

        print("Book added successfully!")

    def remove_book(self, book_id):
        """Remove a book"""
        for book in self.book:

            if book["id"] == book_id:
                self.books.remove(book)
                self.save_books()
                print("Book removed successfully.")

    def update_book(self, book_id, new_title, new_category, new_author):
        """Update book information"""

        for book in self.books:
            if book["id"] == book_id:

                book["title"] = new_title
                book["category"] = new_category
                book["author"] = new_author

                self.save_books()
                print("Book updated successfully.")
                return
            
    def search_book(self, keyword):
        """Search books by title or author"""

        found = False

        for book in self.books:
            if keyword.lower() in book["title"].lower() or keyword.lower() in book["author"].lower():

                print(
                    f"{book['id']}"
                    f"{book['title']}"
                    f"{book['category']}"
                    f"{book['author']}"
                    f"{book['status']}"
                )

                found = True

        if not found:
            print(f"{book['title']} not found.")

    def borrow_book(self, book_id):
        """Borrow a book"""
        for book in self.books:
            if book["id"] == book_id:
                if book["status"] == "available":
                    book["status"] = "borrowed"
                    self.save_books()
                    print("Book borrowed successfully!")
                return
            else:
                print("Book already borrowed.")
                return
            
        print("Book not found.")

    def return_book(self, book_id):
        """Return a book"""
        for book in self.books:
            if book["id"] == book_id:
                if book["status"] == "borrowed":
                    book["status"] = "available"
                    self.save_books()
                    print("Book returned successfully!")
                    return
                else:
                    print("Book was not borrowed.")
                    return
        
        print("Book not found.")
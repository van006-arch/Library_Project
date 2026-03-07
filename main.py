from models.library import Library
from menu.librarian import Librarian
from menu.student import Student


def main():
    library = Library()

    while True:
        print("\n===== Library Management System =====")
        print("1. Librarian")
        print("2. Student")
        print("3. Exit")

        choice = input("Choose option: ")

        try: 
            choice = input("Select role: ")

            if choice == "1":
                Librarian(library)
            elif choice == "2":
                Student(library)
            elif choice == "3":
                print("Exiting system.....")
                break
            else:
                print("Invalid option. Try again.")

        except Exception as e:
            print("Error:", e)

if __name__ == "__main__":
    main()
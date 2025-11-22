#1 create a library class 
class Library:
    book_list =[]
    @classmethod
    def entry_book(cls, book_object):
        cls.book_list.append(book_object)
       # print(f'Book "{book_object}" has been added to the library.')
        
#2. create a book class
class Book:
    def __init__(self, book_id, title, author, availability=True):
        #9 Make attributes pirvate
        self.__book_id = book_id
        self.__title = title
        self.__author = author
        self.__availability = availability
    #getter methods
    @property
    def book_id(self):
        return self.__book_id
    @property
    def title(self):
        return self.__title
    @property
    def author(self):
        return self.__author
    @property
    def availability(self):
        return self.__availability
    #setter methods
    @availability.setter
    def availability(self, value):
        self.__availability = value
        
    #3. string representation of book
    def __str__(self):
        return f'{self.title} by {self.author}'
    # def check_availability(self):
    #     return self.availability
    
    #4. borrow book function
    def borrow_book(self):
        if self.__availability==True:
            self.__availability = False
            print(f'You have borrowed "{self.title}".')
        else:
            print(f'Sorry, "{self.title}" is currently not avaialable.')
     
    #5. return book function
    def return_book(self):
        if self.__availability==False:
            self.__availability = True
            print(f'You have returned "{self.__title}".')
        else:
            print(f'"{self.__title}" was not borrowed.')  
                 
    #6. see book info
    def view_book_info(self):
        availability_status = "Available" if self.__availability else "Not Available"
        print(f'Book ID: {self.__book_id}\nTitle: {self.__title}\nAuthor: {self.__author}\nAvailability: {availability_status}')

#initialize library
b1 = Book(101, "Harry Potter", "J.K. Rowling")
b2 = Book(102, "Python Crash Course", "Eric Matthes", False)
b3 = Book(103, "The Great Gatsby", "F. Scott Fitzgerald")
b4 = Book(104, "To Kill a Mockingbird", "Harper Lee")
b5 = Book(105, "1984", "George Orwell", False)
b6 = Book(106, "The Catcher in the Rye", "J.D. Salinger")
b7 = Book(107, "Pride and Prejudice", "Jane Austen")
b8 = Book(108, "The Hobbit", "J.R.R. Tolkien")
b9 = Book(109, "Moby Dick", "Herman Melville")
b10 = Book(110, "War and Peace", "Leo Tolstoy")

Library.entry_book(b1)
Library.entry_book(b2)
Library.entry_book(b3)
Library.entry_book(b4)
Library.entry_book(b5)
Library.entry_book(b6)
Library.entry_book(b7)
Library.entry_book(b8)
Library.entry_book(b9)
Library.entry_book(b10)


#---------------Menu system-----------------
while True:
    print("\n===== Library Menu =====")
    print("1. View All Books")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Exit")
    
    choice = input("Enter your choice :")
    if choice == '1':
        print("\n--- Book List ---")
        for book in Library.book_list:
            book.view_book_info()
           # print(book)
    elif choice == '2':
        print("\n--- Book List ---")
        for book in Library.book_list:
            book.view_book_info()
        try:
            book_id = int(input("Enter Book ID to borrow: "))
        except:
            print("Invalid input. Please enter a numeric Book ID.")
            continue
      #  book_id = int(input("Enter Book ID to borrow: "))
        found = False
        for book in Library.book_list:
            if book.book_id == book_id:
                book.borrow_book()
                found = True
                break
        if not found:
            print("Book not found")
    elif choice == '3':
    # Show only borrowed books
        booked_books = [book for book in Library.book_list if not book.availability]
        if not booked_books:
            print("No books are currently borrowed.")
            continue
        print("\n--- Borrowed Books ---")
        for book in booked_books:
            book.view_book_info()
            #print(book)
        
        try:
            book_id = int(input("Enter Book ID to return: "))
        except:
            print("Invalid input. Please enter a numeric Book ID.")
            continue

        found = False
        for book in booked_books:
            if book.book_id == book_id:
                book.return_book()
                found = True
                break
        if not found:
            print("Book not found")

    elif choice == '4':
        print("Exiting the library system. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")
                


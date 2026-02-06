class Book:
    # Attributes initialized to blank strings
    author = " "
    title = " "

    # object variables
    def __init__(self, author, title):
        self.author = author
        self.title = title

    # Display function
    def display(self):
        print(f"{self.author} {self.title}")


# inputs the attribute
book1 = Book("J.K Rowling", "Harry Potter and the Goblet of Fire")
book2 = Book("Walter Scott", "Ivanhoe: A Romance")


# Using display function to display object variables assigned to Book Class
book1.display()
book2.display()


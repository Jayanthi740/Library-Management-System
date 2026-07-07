# LibMain.py ----> Main Program
import sys
from LibMenu import Menu
from LibAdd import addBook
from LibDelete import deleteBook
from LibUpdate import updateBook
from LibSearch import searchBook
from LibView import viewSingleBook
from LibView import viewAllBooks
while(True):
    try:
        Menu()
        ch = int(input("Enter your choice: "))

        match(ch):
            case 1:
                addBook()

            case 2:
                updateBook()

            case 3:
                deleteBook()

            case 4:
                viewSingleBook()

            case 5:
                viewAllBooks()

            case 6:
                searchBook()

            case 7:
                print("\tThanks for using this project")
                sys.exit()

            case _:
                print("\tInvalid choice...Try Again")

    except ValueError:
        print("\tPlease don't enter alphabets or symbols.")
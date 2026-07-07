# LibAdd.py ----> Module Name

import pickle
def addBook():
    with open("LIBRARY.data", "ab") as fp:
        print("_" * 50)
        bookid = int(input("\tEnter Book ID: "))
        bookname = input("\tEnter Book Name: ")
        author = input("\tEnter Author Name: ")
        price = float(input("\tEnter Book Price: "))
        print("_" * 50)
        # Create a list object and store book details
        lst = []
        lst.append(bookid)
        lst.append(bookname)
        lst.append(author)
        lst.append(price)
        # Save list object to the file
        pickle.dump(lst, fp)
        print("\t\tBook details saved successfully.")
        print("_" * 50)
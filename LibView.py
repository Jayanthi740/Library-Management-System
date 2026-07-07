# LibView.py ----> Module Name
import pickle
def viewSingleBook():
    records = []
    with open("LIBRARY.data", "rb") as fp:
        while True:
            try:
                record = pickle.load(fp)
                records.append(record)
            except EOFError:
                break
    found = False
    bookid = int(input("Enter Book ID: "))
    for record in records:
        if record[0] == bookid:
            found = True
            break
    print("_" * 50)
    if found:
        print("Book ID     : {}".format(record[0]))
        print("Book Name   : {}".format(record[1]))
        print("Author Name : {}".format(record[2]))
        print("Book Price  : {}".format(record[3]))
    else:
        print("\t\tBook record does not exist")
    print("_" * 50)
def viewAllBooks():
    with open("LIBRARY.data", "rb") as fp:
        print("_" * 60)
        print("\tID\tBook Name\tAuthor\t\tPrice")
        print("_" * 60)
        while True:
            try:
                record = pickle.load(fp)
                print("\t{}\t{}\t{}\t{}".format(record[0], record[1], record[2], record[3]))
            except EOFError:
                print("_" * 60)
                break
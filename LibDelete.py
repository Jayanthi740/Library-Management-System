# LibDelete.py ----> Module Name
import pickle
def deleteBook():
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
    for index in range(len(records)):
        if records[index][0] == bookid:
            recindex = index
            found = True
            break
    print("_" * 50)
    if found:
        del records[recindex]
        with open("LIBRARY.data", "wb") as fp:
            for record in records:
                pickle.dump(record, fp)
        print("\t\tBook record deleted successfully.")
    else:
        print("\t\tBook record not found.")
    print("_" * 50)
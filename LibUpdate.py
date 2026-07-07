# LibUpdate.py ----> Module Name
import pickle
def updateBook():
    records = []
    with open("LIBRARY.data", "rb") as fp:
        while True:
            try:
                record = pickle.load(fp)
                records.append(record)
            except EOFError:
                print("_" * 50)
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
        newprice = float(input("Enter New Book Price: "))
        records[recindex][3] = newprice

        with open("LIBRARY.data", "wb") as fp:
            for record in records:
                pickle.dump(record, fp)
        print("\t\tBook price updated successfully.")
    else:
        print("\t\tBook ID does not exist.")
    print("_" * 50)
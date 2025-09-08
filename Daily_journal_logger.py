JOURNAL_FILE='daily_journal.txt'

def add_entry():
    entry=input("Enter your journal entry:")
    with open(JOURNAL_FILE,'a') as file:
        file.write(entry+'\n')
        print("Entry added sucessfully")

def view_entries():
    try:
        with open(JOURNAL_FILE,'r') as file:
            content=file.read()
            if content:
                print("\n---------Journal Entries---------")
                print(content)
            else:
                print("No entries found.start writing today")
          

    except FileNotFoundError:
        print("No journal file found.Add an entry first!")

def search_entries():
    keyword=input("Enter a keyword to search for:").lower()
    try:
        with open(JOURNAL_FILE,'r') as file:
            content=file.readlines()
            found=False
            print("---------Search Results---------")
            for entry in entries:
              if keyword in entry.lower():
                print(entry.strip())
                found=True

        if not found:
                print("No matching entries found")
    except FileNotFoundError:
        print("No journal file found.Add an entry first!")

def show_menu():
    print("\n-----Daily journal Logger---")
    print("1.Add a new entry")
    print("2.view all entries")
    print("3.search entries by keyword")
    print("4.Exit")

while True:
    show_menu()
    choice=input("Enter your choice(1-4):").strip()

    if choice=="1":
        add_entry()
    elif choice=="2":
        view_entries()
    elif choice=="3":
        search_entries()
    elif choice=="4":
        print("Existing the program.Good bye!")
        break
    else:
        print("Invalid choice.please enter a number between 1 and 4")

from datetime import datetime
import time

def add_entries():
    Entry = input("Please enter you're entry! ")
    with open("Journal.txt","a") as file:
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"{date}-{Entry}\n")
    print("You're file has been made!")

def view_entries():
    with open("Journal.txt","r") as file:
        content = file.read()
        print(content)

def main():
    while True:
        print("Welcome to my journal app!")
        time.sleep(1.5)
        print("You can\n 1. Add a journal,\n 2. View from the journal,\n 3. Exit from this.")
        what_To_Do = input("Which of those options do you want to do? ")
        if what_To_Do == "1":
            add_entries()
        elif what_To_Do == "2":
           view_entries()
        elif what_To_Do == "3":
            print("Goodbye")
            break



main()
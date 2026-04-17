import os

FILE_NAME = "database.txt"

# -------------------------------
# CREATE / APPEND (Persistence)
# -------------------------------
def add_blocker():
    blocker = input("Enter your Daily Blocker: ")

    # Guardar en modo append (a)
    with open(FILE_NAME, "a") as file:
        file.write(blocker + "\n")

    print("Blocker successfully saved.\n")


# READ (Fetch)

def fetch_blockers():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            lines = file.readlines()

            if not lines:
                print("No blockers found.\n")
            else:
                print("\n--- Team Daily Blockers ---")
                for index, line in enumerate(lines, start=1):
                    print(f"{index}. {line.strip()}")
                print("----------------------------\n")
    else:
        print("Warning: database.txt does not exist.\n")


# OVERWRITE WARNING

def overwrite_file():
    if os.path.exists(FILE_NAME):
        confirm = input("Warning: This will overwrite all data. Continue? (yes/no): ").lower()
        if confirm == "yes":
            with open(FILE_NAME, "w") as file:
                file.write("")  # limpia el archivo
            print("File has been overwritten.\n")
        else:
            print("Operation canceled.\n")
    else:
        print("File does not exist. Nothing to overwrite.\n")


# MENU SYSTEM
def menu():
    while True:
        print("=== Team Daily Status System ===")
        print("1. Add Daily Blocker")
        print("2. Fetch All Blockers")
        print("3. Overwrite File")
        print("4. Exit")

        choice = input("Select an option: ")

        if choice == "1":
            add_blocker()
        elif choice == "2":
            fetch_blockers()
        elif choice == "3":
            overwrite_file()
        elif choice == "4":
            print("Exiting system. Goodbye.")
            break
        else:
            print("Invalid option. Try again.\n")



# ENTRY POINT

if __name__ == "__main__":
    menu()


# ================================================
# PROFESSIONAL COMMUNICATION & ENGLISH PRACTICE


Protocol Selection (3-C Rule):

1. I will reach out via Slack because the file error is an immediate blocker and requires a quick response from the team.
2. I would use Email if the issue needs formal documentation and traceability for future reference.
3. I would log the issue in Jira to ensure proper tracking, prioritization, and resolution within the development workflow.


Vocabulary Integration:

This script ensures data Persistence by storing daily blockers in a text file that remains available after execution. 
The system includes a Fetch functionality to retrieve and display stored data efficiently. 
To prevent data loss, it provides a warning before any Overwrite operation is executed. 
If a critical issue occurs, I would Reach out to the team using the appropriate communication channel to ensure rapid resolution.

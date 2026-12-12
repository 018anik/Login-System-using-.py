
# PROJECT: USER LOGIN AND REGISTRATION SYSTEM
# PURPOSE: To allow customers to register and login, while
#          allowing an admin to view registered user details.

import os
import csv
from datetime import datetime

# Name of the external file used to store user information
FILE_NAME = "users.txt"

# Default admin login credentials
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "admin123"

# FUNCTION 1: CREATE THE EXTERNAL FILE

def create_file():
    """
    Checks whether the external file exists.
    If it does not exist, a new file is created with headings.
    """

    if not os.path.exists(FILE_NAME):
        with open(FILE_NAME, "w", newline="") as file:
            writer = csv.writer(file)

            # Write column headings
            writer.writerow([
                "First Name",
                "Surname",
                "Date of Birth",
                "Username",
                "Password"
            ])



# FUNCTION 2: READ USER DETAILS FROM THE FILE


def read_users():
    """
    Reads all registered users from the external file
    and returns them as a list of dictionaries.
    """

    create_file()

    with open(FILE_NAME, "r", newline="") as file:
        reader = csv.DictReader(file)

        users = list(reader)

    return users

# FUNCTION 3: SAVE NEW USER DETAILS


def save_user(first_name, surname, dob, username, password):
    """
    Saves the newly registered user's information
    into the external file.
    """

    with open(FILE_NAME, "a", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            first_name,
            surname,
            dob,
            username,
            password
        ])



# FUNCTION 4: GENERATE USERNAME


def generate_username(first_name, surname, dob):
    """
    Generates a username using:
    First 3 letters of first name +
    First 3 letters of surname +
    First 4 digits of date of birth (DDMM).
    """

    first_part = first_name.lower()[:3]
    surname_part = surname.lower()[:3]

    # Convert DOB into DDMM format
    dob_part = dob.strftime("%d%m")

    username = first_part + surname_part + dob_part

    return username


# FUNCTION 5: VALIDATE PASSWORD


def validate_password(password):
    """
    Checks whether the password meets all coursework rules.

    Requirements:
    1. At least one uppercase letter.
    2. At least one lowercase letter.
    3. At least one number.
    4. Minimum 6 and maximum 12 characters.
    """

    has_uppercase = False
    has_lowercase = False
    has_number = False

    for character in password:

        if character.isupper():
            has_uppercase = True

        elif character.islower():
            has_lowercase = True

        elif character.isdigit():
            has_number = True

    # Check all password requirements
    if (has_uppercase and has_lowercase and has_number
            and 6 <= len(password) <= 12):

        return True

    return False


# FUNCTION 6: USER SIGNUP


def user_signup():

    print("\n========== USER SIGNUP ==========")

    # Ask for customer's first name
    first_name = input("Enter your first name: ").strip()

    while not first_name.replace(" ", "").isalpha() or not first_name:
        print("Please enter a valid first name.")
        first_name = input("Enter your first name: ").strip()

    # Ask for customer's surname
    surname = input("Enter your surname: ").strip()

    while not surname.replace(" ", "").isalpha() or not surname:
        print("Please enter a valid surname.")
        surname = input("Enter your surname: ").strip()

    # Ask for date of birth
    while True:

        dob_input = input("Enter your date of birth (DD/MM/YYYY): ")

        try:
            dob = datetime.strptime(dob_input, "%d/%m/%Y")
            break

        except ValueError:
            print("Invalid date. Please use DD/MM/YYYY.")

    # Generate username automatically from the above function
    username = generate_username(first_name, surname, dob)

    print("\nYour generated username is:", username)

    # Check whether username already exists
    users = read_users()

    for user in users:

        if user["Username"] == username:
            print("This username already exists.")
            print("Registration unsuccessful.")
            return

    # Ask user to create a password
    print("\nCreate your password.")
    print("Password requirements:")
    print("- At least one uppercase letter")
    print("- At least one lowercase letter")
    print("- At least one number")
    print("- Between 6 and 12 characters")

    while True:

        password = input("\nEnter your password: ")

        if validate_password(password):
            break

        else:
            print("Invalid password!")
            print("Please follow all the password requirements.")

    # Save user details into external file
    save_user(first_name, surname, dob_input, username, password)

    print("\nRegistration successful!")
    print("Your username is:", username)
    print("Please remember your username and password.")

# FUNCTION 7: USER LOGIN

def user_login():

    print("\n========== USER LOGIN ==========")

    # Ask for username
    entered_username = input("Enter your username: ")

    users = read_users()

    # Search for the username in the stored records
    selected_user = None

    for user in users:

        if user["Username"] == entered_username:
            selected_user = user
            break

    # Reject incorrect username
    if selected_user is None:

        print("\nUsername not found!")
        print("Access denied.")

        return

    # Allow a maximum of three incorrect password attempts
    attempts = 3

    while attempts > 0:

        entered_password = input("Enter your password: ")

        if entered_password == selected_user["Password"]:

            print("\nLogin successful!")
            print("Welcome,", selected_user["First Name"], "!")
            return

        else:

            attempts -= 1

            print("\nIncorrect password!")

            if attempts > 0:
                print("Attempts remaining:", attempts)

    # Access denied after three incorrect attempts
    print("\nMaximum login attempts reached.")
    print("Access denied!")

# FUNCTION 8: ADMIN LOGIN

def admin_login():

    print("\n========== ADMIN LOGIN ==========")

    # Ask for admin credentials
    entered_username = input("Enter admin username: ")
    entered_password = input("Enter admin password: ")

    # Compare entered credentials with default credentials
    if (entered_username == ADMIN_USERNAME and
            entered_password == ADMIN_PASSWORD):

        print("\nAdmin login successful!")

        admin_dashboard()

    else:

        print("\nIncorrect admin credentials.")
        print("Access denied!")

# FUNCTION 9: ADMIN DASHBOARD

def admin_dashboard():
    """
    Displays all registered users directly on the screen.
    No need to open the external file manually.
    """

    print("\n==============================================")
    print("                 ADMIN PANEL")
    print("==============================================")

    users = read_users()

    if len(users) == 0:

        print("\nNo registered users found.")

        return

    # Display all registered user details
    print("\nREGISTERED USERS")
    print("-" * 75)

    print("{:<5} {:<15} {:<15} {:<15} {:<15}".format(
        "ID", "First Name", "Surname", "Username", "Password"
    ))

    print("-" * 75)

    for index, user in enumerate(users, start=1):

        print("{:<5} {:<15} {:<15} {:<15} {:<15}".format(
            index,
            user["First Name"],
            user["Surname"],
            user["Username"],
            user["Password"]
        ))

    print("-" * 75)

    # Display total number of registered users
    print("\nTotal registered users:", len(users))


# FUNCTION 10: MAIN MENU


def main():

    # Create external file before starting the program
    create_file()
   

    while True:

        print("\n")
        print("=" * 45)
        print("       USER LOGIN MANAGEMENT SYSTEM")
        print("=" * 45)

        print("\n1. User Signup")
        print("2. User Login")
        print("3. Admin Login")
        print("4. Exit")

        # Ask the user to select an option
        choice = input("\nEnter your choice (1-4): ")

        # Perform the selected operation
        if choice == "1":

            user_signup()

        elif choice == "2":

            user_login()

        elif choice == "3":

            admin_login()

        elif choice == "4":

            print("\nThank you for using the system!")
            print("Program closed successfully.")

            break

        else:

            print("\nInvalid choice!")
            print("Please select an option between 1 and 4.")

# PROGRAM EXECUTION

# This ensures the main function runs when this file is executed directly, but not when imported as a module.

if __name__ == "__main__":

    main()

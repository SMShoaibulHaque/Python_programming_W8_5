
import loginLib


def main():
    print("Program starting.")

    while True:
        print("Options:")
        print("1 - Login")
        print("2 - Register")
        print("0 - Exit")

        choice = input("Your choice: ")

        if choice == "1":
            username = input("Insert username: ")
            password = input("Insert password: ")

            if loginLib.login(username, password):
                print("Authentication successful!")

                while True:
                    print("\nUser menu:")
                    print("1 - View profile")
                    print("2 - Change password")
                    print("0 - Logout")

                    user_choice = input("Your choice: ")

                    if user_choice == "1":
                        profile = loginLib.viewProfile(username)

                        if profile:
                            print(f"Profile ID {profile[0]} - {profile[1]}")

                    elif user_choice == "2":
                        new_password = input("Insert new password: ")
                        loginLib.change_password(username, new_password)
                        print("Password changed successfully!")

                    elif user_choice == "0":
                        print("Logging out...")
                        break

            else:
                print("Authentication failed!")

        elif choice == "2":
            username = input("Insert username: ")
            password = input("Insert password: ")

            loginLib.register(username, password)
            print("User registration completed!")

        elif choice == "0":
            print("Exiting program.")
            break

    print("\nProgram ending.")


if __name__ == "__main__":
    main()

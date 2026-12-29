
import requests

BASE_URL = "http://127.0.0.1:8000"


def main():

    while True:

        print("\n===== STUDENT MANAGEMENT SYSTEM =====")
        print("1. Add Student")
        print("2. View Students")
        print("3. View One Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":

            name = input("Enter name: ")
            age = int(input("Enter age: "))
            department = input("Enter department: ")
            marks = int(input("Enter marks: "))

            response = requests.post(
                f"{BASE_URL}/students",
                json={
                    "name": name,
                    "age": age,
                    "department": department,
                    "marks": marks
                }
            )

            print(response.status_code, response.json())


        elif choice == "2":

            response = requests.get(f"{BASE_URL}/students")

            print(response.status_code)
            print(response.json())


        elif choice == "3":

            student_id = input("Enter student ID: ")

            response = requests.get(
                f"{BASE_URL}/students/{student_id}"
            )

            print(response.status_code, response.json())


        elif choice == "4":

            student_id = input("Enter student ID: ")

            name = input("Enter new name: ")
            age = int(input("Enter new age: "))
            department = input("Enter new department: ")
            marks = int(input("Enter new marks: "))

            response = requests.put(
                f"{BASE_URL}/students/{student_id}",
                json={
                    "name": name,
                    "age": age,
                    "department": department,
                    "marks": marks
                }
            )

            print(response.status_code, response.json())


        elif choice == "5":

            student_id = input("Enter student ID: ")

            response = requests.delete(
                f"{BASE_URL}/students/{student_id}"
            )

            print(response.status_code, response.json())


        elif choice == "6":

            print("Thank you!")
            break


        else:

            print("Invalid choice!")


if __name__ == "__main__":
    main()

# STUDENT MANAGEMENT SYSTEM

students = [
    {
        "ID": 1,
        "Name": "Divya",
        "Age": 20,
        "Gender": "Female",
        "Location": "Hyderabad"
    },
    {
        "ID": 2,
        "Name": "Rahul",
        "Age": 21,
        "Gender": "Male",
        "Location": "Vijayawada"
    },
    {
        "ID": 3,
        "Name": "Priya",
        "Age": 19,
        "Gender": "Female",
        "Location": "Guntur"
    },
    {
        "ID": 4,
        "Name": "Arjun",
        "Age": 22,
        "Gender": "Male",
        "Location": "Chennai"
    },
    {
        "ID": 5,
        "Name": "Sneha",
        "Age": 20,
        "Gender": "Female",
        "Location": "Bengaluru"
    }
]

student_id = 6

while True:

    print("\n========================================")
    print("       STUDENT MANAGEMENT SYSTEM")
    print("========================================")
    print("1. Add Student")
    print("2. Display All Students")
    print("3. Update Student Details")
    print("4. Delete Student")
    print("5. Exit")
    print("========================================")

    choice = input("Enter Your Choice: ")

    # 1. ADD STUDENT
    if choice == "1":

        print("\n---------- ADD STUDENT ----------")

        while True:
            name = input("Enter Name: ")

            if name.strip() and name.replace(" ", "").isalpha():
                break
            else:
                print("Invalid Value. Name should be a string.")

        age = input("Enter Age: ")

        while not (age.isdigit() and int(age) > 0):
            print("Invalid age.")
            age = input("Enter the new age: ")

        age = int(age)

        gender = input("Enter Gender: ")
        location = input("Enter Location: ")

        student = {
            "ID": student_id,
            "Name": name,
            "Age": age,
            "Gender": gender,
            "Location": location
        }

        students.append(student)

        print("\nStudent Added Successfully!")
        print("Generated Student ID:", student_id)

        student_id += 1

    # 2. DISPLAY ALL STUDENTS
    elif choice == "2":

        print("\n---------- ALL STUDENT DETAILS ----------")

        if not students:
            print("No Student Records Found.")

        else:
            print("-" * 75)
            print(f"{'ID':<8}{'Name':<15}{'Age':<8}{'Gender':<12}{'Location':<20}")
            print("-" * 75)

            for s in students:
                print(f"{s['ID']:<8}{s['Name']:<15}{s['Age']:<8}{s['Gender']:<12}{s['Location']:<20}")

            print("-" * 75)

    # 3. UPDATE STUDENT
    elif choice == "3":

        print("\n---------- UPDATE STUDENT DETAILS ----------")

        sid = input("Enter Student ID: ")

        if not sid.isdigit():
            print("Invalid Student ID.")
            continue

        found = False

        for s in students:

            if s["ID"] == int(sid):

                found = True

                print("\nStudent Found!")
                print("Current Name:", s["Name"])
                print("Current Age:", s["Age"])
                print("Current Gender:", s["Gender"])
                print("Current Location:", s["Location"])

                while True:
                    new_name = input("Enter the new name: ")

                    if new_name.strip() and new_name.replace(" ", "").isalpha():
                        break
                    else:
                        print("Invalid Value. Name should be a string.")

                new_age = input("Enter the new age: ")

                while not (new_age.isdigit() and int(new_age) > 0):
                    print("Invalid age.")
                    new_age = input("Enter the new age: ")

                new_gender = input("Enter the new gender: ")
                new_location = input("Enter the new location: ")

                s["Name"] = new_name
                s["Age"] = int(new_age)
                s["Gender"] = new_gender
                s["Location"] = new_location

                print("\nStudent Details Updated Successfully!")
                break

        if not found:
            print("Student ID Not Found.")

    # 4. DELETE STUDENT
    elif choice == "4":

        print("\n---------- DELETE STUDENT ----------")

        sid = input("Enter Student ID: ")

        if not sid.isdigit():
            print("Invalid Student ID.")
            continue

        found = False

        for s in students:

            if s["ID"] == int(sid):

                students.remove(s)
                found = True

                print("Student Deleted Successfully!")
                break

        if not found:
            print("Student ID Not Found.")

    # 5. EXIT
    elif choice == "5":

        print("\nThank You!")
        print("Exiting Student Management System...")
        break

    else:
        print("Invalid Choice! Please Enter 1 to 5.")
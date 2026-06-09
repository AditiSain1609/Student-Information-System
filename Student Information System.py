student_details = {
    1: {
        "name": {"First_name": "Aditi", "Last_name": "Saini"},
        "marks": {"Science": 93, "Math": 95, "English": 80}
    },
    2: {
        "name": {"First_name": "Yadram", "Last_name": "Sharma"},
        "marks": {"Science": 90, "Math": 98, "English": 85}
    }
}

student_details[3] = {
    "name": {"First_name": "Aman", "Last_name": "Yadav"},
    "marks": {"Science": 85, "Math": 90, "English": 92}
}

while True:
    print("\n--- Student Information System ---")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Update Marks")
    print("4. Search Student")
    print("5. Find Topper")
    print("6. Exit")

    choice = input("Enter choice: ")


    if choice == "1":
        student_id = int(input("Enter Student ID: "))
        first_name = input("Enter First Name: ")
        last_name = input("Enter Last Name: ")

        science = int(input("Enter Science Marks: "))
        math = int(input("Enter Math Marks: "))
        english = int(input("Enter English Marks: "))

        student_details[student_id] = {
            "name": {
                "First_name": first_name,
                "Last_name": last_name
            },
            "marks": {
                "Science": science,
                "Math": math,
                "English": english
            }
        }

        print("Student Added Successfully!")

    
    elif choice == "2":
        for student_id, student_info in student_details.items():
            print(f"\nStudent ID: {student_id}")

            name = student_info["name"]
            print(f"Name: {name['First_name']} {name['Last_name']}")

            print("Marks:")
            for subject, score in student_info["marks"].items():
                print(f"{subject}: {score}")

    
    elif choice == "3":
        student_id = int(input("Enter Student ID: "))

        if student_id in student_details:
            subject = input(
                "Enter Subject (Science/Math/English): "
            )

            if subject in student_details[student_id]["marks"]:
                update_marks = int(input("Enter New Marks: "))

                student_details[student_id]["marks"][subject] = update_marks

                print("Marks Updated Successfully!")
            else:
                print("Invalid Subject!")
        else:
            print("Student ID Not Found!")

    
    elif choice == "4":
        student_id = int(input("Enter Student ID to Search: "))

        if student_id in student_details:
            student = student_details[student_id]

            print(f"\nStudent ID: {student_id}")
            print(
                f"Name: {student['name']['First_name']} "
                f"{student['name']['Last_name']}"
            )

            print("Marks:")
            for subject, marks in student["marks"].items():
                print(f"{subject}: {marks}")
        else:
            print("Student Not Found!")

    
    elif choice == "5":
        topper_id = None
        highest_marks = 0

        for student_id, student_info in student_details.items():
            total = sum(student_info["marks"].values())

            if total > highest_marks:
                highest_marks = total
                topper_id = student_id

        topper = student_details[topper_id]

        print("\n--- Topper Details ---")
        print(f"Student ID: {topper_id}")
        print(
            f"Name: {topper['name']['First_name']} "
            f"{topper['name']['Last_name']}"
        )
        print(f"Total Marks: {highest_marks}")

    
    elif choice == "6":
        print("Thank You!")
        break

    else:
        print("Invalid Choice! Please try again.")
        
        
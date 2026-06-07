student=[]

while True:
    print("//Menu//")
    print("1. Add details")
    print("2. Search Student")
    print("3. Update marks")
    print("4. View all student")
    print("5. Delete")
    print("6. Exit")

    choose=int(input("Choose form 1-6"))
    
    if(choose==1):
        name=input("Enter name of student ")
        rollno=int(input("Enter roll_no of student "))
        marks=int(input("Enter marks of student "))

        students={
            "name":name,
            "rollno": rollno,
            "marks":marks,
        }
        student.append(students)

        print("Data entered successfully")
    
    elif choose == 2:
        search_roll = int(input("Enter roll number to search: "))

        found = False

        for s in student:
            if s["rollno"] == search_roll:
                print("Student found:")
                print("Name:", s["name"])
                print("Roll No:", s["rollno"])
                print("Marks:", s["marks"])
                found = True
                break

        if not found:
            print("Student not found")
    
    elif choose == 3:
        search_roll = int(input("Enter roll number to update marks: "))

        found = False

        for s in student:
            if s["rollno"] == search_roll:
                new_marks = int(input("Enter new marks: "))
                s["marks"] = new_marks
                print("Marks updated successfully")
                found = True
                break

        if not found:
            print("Student not found")

    elif choose == 4:

        if(len(student)==0):
            print("No details of student entered")
        else:
            print("Details of student is:")
            count=1
            for details in student:
                print(f"number{count}--> {details['name']}, {details['rollno']}, {details['marks']}")
                count=count+1

        
    elif choose == 5:
        search_roll = int(input("Enter roll number to delete: "))

        found = False

        for s in student:
            if s["rollno"] == search_roll:
                student.remove(s)
                print("Rollno:",search_roll, "deleted successfully")
                found = True
                break

        if not found:
            print("Student not found")

    elif choose == 6:
        print("Exited successfully")
        break

    else:
        print("Invalid data")
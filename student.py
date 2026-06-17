student={}
while True:
    print("\n  STUDENT MANAGEMENT SYSTEM")
    print("1.Add student")
    print("2.View student")
    print("3.Search student")
    print("4.Delete student")
    print("5.Exit")

    choice=input("Enter your choice")

    if choice=="1":
        regno=input("Enter your register number")
        name=input("Enter your name")
        age=input("Enter your age")
        department=input("Enter your department")
        mail=input("Enter your mail")
        print("student added successfully")

        student[regno]={
            "name":name,
            "age":age,
            "department":department,
            "mail":mail
        }

    elif choice=="2":
        if len (student)==0:
            print("no student found")
        else:
            for regno,detail in student.items():
                print("regno:",regno)
                print("name:",detail["name"])
                print("age:",detail["age"])
                print("department:",detail["department"])
                print("mail:",detail["mail"])

    elif choice=="3":
        regno=input("Enter a register number to view")
        if regno in student:
            print("\n student found")
            print("name:",student[regno]["name"])
            print("age:",student[regno]["age"])
            print("department:",student[regno]["department"])
            print("mail:",student[regno]["mail"])
        else:
            print("student not found")

    elif choice=="4":
        regno=input("Enter a register number to delete")
        if regno in student:
            del student[regno]
            print("student deleted")
        else:
            print("student not found")

    elif choice=="5":
        print("Thankyou")
        break
    else:
      print("invalid")




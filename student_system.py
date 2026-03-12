import mysql.connector
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="Student_DB"
)
cursor =db.cursor()
print("\nDatabase connected successfully")


while True:
    print("\n ----Student Management System ----")
    print("1.Add Student Details")
    print("2.View Student Details")
    print("3.Update Student Details")
    print("4.Delete Student Details")
    print("5.Search Student")
    print("6.Exit")

    choice = input("\nEnter Your Choice: ")

    if choice == "1":
        id =int(input("Enter Student\'s Rollno: "))
        name =input("Enter Student\'s Name: ")
        age =int(input("Enter Student\'s Age: "))

        while age < 18:
            print("\nAge should be greater than 18")
            age=int(input("Re-enter Age: "))
                  
        course =input("Enter Student\'s Course: ")
        query ="INSERT INTO Student VALUES (%s,%s,%s,%s)"
        cursor.execute(query,(id,name,age,course))
        db.commit()
        print("\nStudent Details Added Successfully")

    elif choice=="2":
        cursor.execute("SELECT * FROM Student")
        records= cursor.fetchall()
        if len(records)== 0:
            print("No Records Found")
        
        else:
            print("+---------+-------------+-----+--------------+")
            print("| Roll_No | Name        | Age | Course       |")
            print("+---------+-------------+-----+--------------+")

            for row in records:
                print("| {:<7} | {:<11} | {:<3} | {:<12} |". format(row[0],row[1],row[2],row[3]))
        
            print("+---------+-------------+-----+--------------+")

    elif choice=="3":
        id=int(input("\nEnter Rollno of Student whoes Course is to be Updated : "))
        cursor.execute("SELECT * FROM Student WHERE Roll_No=%s",(id,))
        Student =cursor.fetchone()

        if Student is None:
                print("\nStudent Rollno Not Found")

        else:
                print("\nWhat Do You Want to Update ?\n")
                print("1.Update Name")
                print("2.Update Age")
                print("3.Update Course")

                op = input("Enter Option :")

                if op == "1":
                    name = input("Enter new name : ")
                    query="UPDATE Student SET Name=%s WHERE Roll_No=%s"
                    cursor.execute(query,(name,id,))
                    db.commit()
                    print("\nName Updated Successfully")

                elif op == "2":
                    age=int(input("Enter new age : "))
                    while age < 18:
                        print("Age Must be Greater than 18")
                        age=int(input("Re-Enter Age:"))
                    
                    query = "UPDATE Student SET Age=%s WHERE Roll_No=%s"
                    cursor.execute(query,(age,id,))
                    db.commit()
                    print("\nAge Updated Successfully")

                elif op =="3":

                    course=input("Enter New Course : ")
                    query= "UPDATE Student SET Course=%s WHERE Roll_No=%s"
                    cursor.execute(query,(course,id,))
                    db.commit()
                    print("\nCourse Updated Successfully")

    elif choice == "4":
        id=int(input("\nEnter Rollno of Student to be Deleted : "))

        query="DELETE FROM Student WHERE Roll_No=%s"
        cursor.execute(query,(id,))

        db.commit()
        print("\nStudent Details Deleted")

    elif choice =="5":
        id=int(input("\nEnter Rollno to be Searched: "))
        cursor.execute("SELECT * FROM Student WHERE Roll_No =%s",(id,))
        record=cursor.fetchone()

        if record is None:
            print("\nStudent Not Found")

        else:
            print("\nStudent Details")
            print("Roll_No:",record[0])
            print("Name:",record[1])
            print("Age:",record[2])
            print("Course:",record[3])

    elif choice == "6":
        print("\nProgram Closed\n")
        break
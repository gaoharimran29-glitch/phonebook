import mysql.connector
mydb = mysql.connector.connect(host='localhost' , user='root' , passwd='your_sql_password')
mycursor = mydb.cursor()
mycursor.execute("use phonebook")

while True:
    print('-----PhoneBook-----')
    print("1. Add a new contact")
    print("2. Delete a contact")
    print("3. View all contacts")
    print("4. Update an existing contact")
    print("5. Exit")
    user_choice = int(input("Enter your choice: "))
    if (user_choice==1):
        x = int(input("How many contacts you want to add: "))
        for i in range(1,x+1):
            name = str(input("Name: "))
            phone_no = int(input("Phone: "))
            email = str(input("Email: "))
            data1 = (name , phone_no , email)
            query1 = "insert into contacts (name , phone_no , email) values (%s , %s,  %s) "
            try:
               mycursor.execute(query1,data1)
               mydb.commit()
               print(mycursor.rowcount, "Record(s) added... ")
            except Exception as e:
                print(e)

    elif (user_choice==2):
        y = int(input("Enter how many numbers you want to delete: "))
        for i in range(1,y+1):
            phone = int(input("Enter phone no. you want to delete: "))
            data2 = [phone]
            query2 = "delete from contacts where phone_no=%s"
            try:
               mycursor.execute(query2,data2)
               mydb.commit()
               print(mycursor.rowcount , "Record(s) deleted.... ")
            except Exception as e:
                print(e)  

    elif (user_choice==3):
        query3 = "select * from contacts"
        try:
           mycursor.execute(query3)
           print("All Contacts: ")
           for rec in mycursor:
               print(rec)
        except Exception as e:
                print(e)

    elif (user_choice==4):
        z = str(input("Enter phone no. of the record you want to update: "))
        data3 = [z]
        query4 = "select * from contacts where phone_no=%s"
        try:
           mycursor.execute(query4,data3)
           for i in mycursor:
               print(i)
        except Exception as e:
            print(e)
        field = str(input("Enter field you want to update (name/phone_no/email): "))
        update = str(input("Enter new data : "))
        query5 = "update contacts set "+field+"=%s where phone_no=%s"
        data4 = (update,z)
        try: 
          mycursor.execute(query5,data4)
          mydb.commit()
          print(mycursor.rowcount, "Record(s) updated... ")
        except Exception as e:
            print(e)
    
    elif (user_choice==5):
        print("Programme Exited Succesfully... ")
        break

    else:
        print("You entered wrong input.")
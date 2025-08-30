# 📞 PhoneBook Application (Python + MySQL)

This is a simple **PhoneBook Management System** built with **Python** and **MySQL**.  
It allows you to **Add, Delete, View, and Update** contacts stored in a MySQL database.

---

## 🚀 Features
- Add new contacts (Name, Phone Number, Email)
- Delete contacts by phone number
- View all saved contacts
- Update existing contacts (name / phone number / email)
- Exit option to close the program

---

## 🛠️ Requirements
Make sure you have the following installed:

- [Python 3](https://www.python.org/downloads/)
- [MySQL](https://dev.mysql.com/downloads/installer/)
- Python MySQL Connector  
  Install using:
  ```bash
  pip install mysql-connector-python
  ```

---

## ⚙️ Database Setup
1. Open MySQL shell or any MySQL client.
2. Create a database:
   ```sql
   CREATE DATABASE phonebook;
   ```
3. Switch to the database:
   ```sql
   USE phonebook;
   ```
4. Create a table:
   ```sql
   CREATE TABLE contacts (
       name VARCHAR(50),
       phone_no BIGINT PRIMARY KEY,
       email VARCHAR(100)
   );
   ```

---

## ▶️ How to Run
1. Clone this repository or copy the code file.
2. Update your **MySQL username & password** inside the code:
   ```python
   mydb = mysql.connector.connect(
       host='localhost',
       user='root',
       passwd='your_password_here'
   )
   ```
3. Run the script:
   ```bash
   python phonebook.py
   ```
4. Follow the menu on the terminal to add, delete, view or update contacts.

---

## 📸 Sample Menu
```
-----PhoneBook-----
1. Add a new contact
2. Delete a contact
3. View all contacts
4. Update an existing contact
5. Exit
```

---

## ✅ Example
- Add multiple contacts at once  
- Delete contact by phone number  
- View all contacts stored in MySQL  
- Update name, phone number or email of an existing record  

---

## 📌 Note
- Phone number is set as **Primary Key**, so duplicates are not allowed.  
- If you get any error, check your database/table structure and ensure MySQL is running.  

---

👨‍💻 **Author:** Imran

from db import myCursor, myBD

## Create CRUD operations for each table
## for doctor

# name = input("doctor's name: ")
# spec = input("doctor's specialization: ")
# email = input("doctr's email: ")
# password = input("PIN ")
# phone = input("Phone: ")

def add_doctor(name, specialization, email, password, phone_number):
    query = "INSERT INTO doctors (name, specialization, email, password, phone_number) VALUES (%s, %s, %s, %s, %s)"
    values = (name, specialization, email, password, phone_number)
    myCursor.execute(query, values)
    myBD.commit()
    print("Doctor added successfully!")
    myCursor.close()
    myBD.close()


operate = True
# while operate:
for i in range(3):
    print("Collect Data", i)
    # choice = input("""
    #         for doctor's data, press 1,
    #         for patient's data, press 2
    #     """)
    # if choice == "1":
    name = input("doctor's name: ")
    spec = input("doctor's specialization: ")
    email = input("doctr's email: ")
    password = input("PIN ")
    phone = input("Phone: ")

    add_doctor(name=name, specialization=spec, email=email, password=password, phone_number=phone)
    print("Good")






# def view_doctors():
    # connection = create_connector()
    # cursor = connection.cursor()
    # cursor.execute("SELECT * FROM doctors")
    # for doctor in cursor.fetchall():
    #     print(doctor)
    # cursor.close()
    # connection.close()
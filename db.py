"""
Project Requirements 
CRUD --
Doctors, Patients and Non-staff

--- Steps
Create Database

"""

# doctor_list =[]
# doctor_dict =[]

# #Register Doctors
# full_name = input("Doctor's fullname")
# speciality = input("Doctor's speciality")
# experience_year = int(input("year of experience"))

# doctor_list.append(full_name)
# doctor_list.append(speciality)

# print("doctor_list")

import mysql.connector 

myBD = mysql.connector.connect(
        host = 'localhost',
        user = 'root',
        password = 'Abiodun@1',
        database = 'hospiru_DB',
        auth_plugin = 'mysql_native_password'
)

myCursor = myBD.cursor()

# print("connected")

# myCursor.execute("CREATE DATABASE hospiru_DB")

# myCursor.execute("""
# CREATE TABLE doctors (
# 	doctor_id int AUTO_INCREMENT PRIMARY KEY,
#     name VARCHAR(100),
#     specialization VARCHAR(100),
#     email VARCHAR(100),
#     password VARCHAR(50),
#     phone_number VARCHAR(15)
# );
# """)

# myCursor.execute("""
#     CREATE TABLE patients (
# 	patient_id  int AUTO_INCREMENT PRIMARY KEY,
#     name VARCHAR(100),
#     age int,
#     gender VARCHAR(10),
#     email VARCHAR(100),
#     phone_number VARCHAR(15)
# );
# """)

# myCursor.execute("""
#     CREATE TABLE nonstaff (
# 	staff_id int AUTO_INCREMENT PRIMARY KEY,
#     name VARCHAR(100),
#     role VARCHAR(100),
#     email VARCHAR(100),
#     phone_number VARCHAR(15)
# );
# """)

# myCursor.execute("""
#     CREATE TABLE appointments (
# 	appointment_id int AUTO_INCREMENT PRIMARY KEY,
# 	doctor_id int,
# 	patient_id int,
# 	appointment_date VARCHAR(50),
# 	appointment_status VARCHAR(50) DEFAULT 'Pending',
# 	FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id),
# 	FOREIGN KEY (patient_id) REFERENCES patients(patient_id)
# );
# """)

# myCursor.execute("""
#     UPDATE TABLE doctors(
#                  )
# """)

import sqlite3
# connecting to the database
connection=sqlite3.connect('student.db')

#Create a cursor object to insert record, create table
cursor=connection.cursor()

# Creatting table
table_info='''
CREATE TABLE Students (Name VARCHAR(50), Class VARCHAR(25), Section VARCHAR(25), Marks INT);
'''

cursor.execute(table_info)

## INSERTING RECORDS
cursor.execute('''INSERT INTO Students VALUES ('Aditya', 'CS', 'A', 85)''')
cursor.execute('''INSERT INTO Students VALUES ('Adesh', 'DS', 'A', 90)''')
cursor.execute('''INSERT INTO Students VALUES ('Aarav', 'CS', 'B', 88)''')
cursor.execute('''INSERT INTO Students VALUES ('Ananya', 'AI', 'A', 92)''')
cursor.execute('''INSERT INTO Students VALUES ('Meenakshi', 'DS', 'B', 85)''')
cursor.execute('''INSERT INTO Students VALUES ('Anish', 'CS', 'C', 85)''')
cursor.execute('''INSERT INTO Students VALUES ('Sanjay', 'AI', 'C', 85)''')
cursor.execute('''INSERT INTO Students VALUES ('Riya', 'CS', 'A', 85)''')

print('The inserted records are')

data=cursor.execute('''SELECT * FROM Students''')

for row in data:
    print(row)

# Commit the r=changes into the databse
connection.commit() 
connection.close()
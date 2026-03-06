def students_book():
 registration_book = [] 
 while True:  
   try:  
     action = input("choose action(add/remove/update/list/exit):") 
     if action == "add": 
      name = input("enter name") 
      contact = int(input("enter contact")) 
      age  = int(input("enter your age")) 
      sex = input("enter gender")

      registration_book.append([name, contact, age, sex])
      print(f"{name}student registered.\n")

     elif action == "remove":
       name = input("enter name")
       
       for student in registration_book:
        if student[0] == name: 
         registration_book.remove(name)
         print(f"{name}student removed successfully.\n")
        else:
         print("student not found.\n")
         break
     elif action == "update":
       name = input("enter name:")
       for student in registration_book:
         if student[0] == name:
            student[1] == int(input("new contact"))
            student[2] == int("new age") 
            student[3] == input("enter gender")

            print(f"{name}student successfully updated.\n")
            break
         else:
           print("student not found.\n")

     elif action =="list":
       if registration_book:
         print("registered students")
         for student in registration_book:
           print(student)
       else:
         print("no student registered yet.\n")    
        
     elif action == "exit":
       print("end")
       break
     
     else:
      print("invalid action.select add/remove/update/list/exit.\n")
   except Exception as e:
     print(f"error as {e}.\n")

students_book()
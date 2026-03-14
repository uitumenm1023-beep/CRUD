while True:
    a = int(input("1. Show user's\n2. Add users \n3. Update user's \n4. Delete student \n5. Exit : "))
    if a == 1:
        with open("data@.txt","r") as file:
            print(file.read())
            
            
    elif a == 2:
        d = input("id?: ")
        b = input("What is user's first name: ")
        c = input("What is user's last name?: ")
        m = input("What is user's email?: ")
        p = int(input("what's user's phone number?: "))
        
        
        with open("data@.txt","a") as file:
            file.write(f"\n{d}, {b}, {c}, {m}, {p}")
            
    elif a == 3:
        h = int(input("old id?: "))

        u = input("new first name?: ")
        
        f = input("new last name?: ")

        x = input("new email?: ")
        
        j = int(input("new phone number?: "))
        
        with open("data@.txt","r") as file:
            lines = file.readlines()
        updated_info = []
        for line in lines:
            print(line)
            id, first_name, last_name, email, phone_number  = line.strip().split(",")
            if id == h:
                updated_info.append(f"{h},{u},{f},{x},{j}")
            else:
                updated_info.append(line)
        with open("data@.txt","w") as file:
            file.writelines(updated_info)
            
    elif a == 4:
        g = input("which student you want to delete? write the id: ")
        
        with open("data@.txt","r") as file:
            lines = file.readlines()
        with open("data@.txt","w") as file:
            for line in lines:
                if not line.startswith(g):
                    file.write(line)
                    
                    
            
        
    elif a == 5:
        break
import tinydb
print("*-*"*13)
actions = ["1.Opening an Account", "2.View Customers", "3.Customer Search",
"4.Increase in balance", "5.Decrease in balance", "6.Edit Customer", "7.Exit"]


db = tinydb.TinyDB("bank.json")

while True:
  
    for item in actions:
        print(item)
    print("*-*"*13)
    choice = input("Select an option . ")

    if choice == "1":
        national_code = input("Enter the national code...")
        name = input("Enter the name... ").lower()
        family = input("Enter the   family... ").lower()
        phone = input("Enter the phone... ")
        balance = input("Enter the balance... ")

        while not balance.isdigit() or int(balance) <= 0:
            balance = input("Please enter a valid positive number: ")
        balance = int(balance)    
       



        User = tinydb.Query()
        result = db.search(User.national_code == national_code)

        if not result:
            print("*-*"*10)
            print(f"{'*'*10} National code is available. {'*'*10}")    
            print("*-*"*10)
            
            customer = {
                "national_code": national_code,
                "name": name,
                "family": family,
                "phone": phone,
                "balance": balance
            }
            db.insert(customer)

            print("*-*"*10)
            print(f"{'*'*10} Account created successfully {'*'*10}")    
            print("*-*"*10)

        else:
            print("*-*"*10)
            print(f"{'*'*10} This national code is already registered {'*'*10}")    
            print("*-*"*10)

    elif choice == "2":
        data = db.all()
        if not data :
            print("*-*"*15)
            print(f"{'*'*10} No customers found! {'*'*10} ")
            print("*-*"*15)
        else:
            print("*-*"*13)
            for items in data :
                print("=="*20)
                print(f"{'*'*10} Name: {items['name']} {'*'*14}")
                print(f"{'*'*10} Family: {items['family']} {'*'*15}")
                print(f"{'*'*10} Phone: {items['phone']} {'*'*10}")
                print(f"{'*'*10} Balance: {items['balance']} {'*'*15}")
                print("=="*20)    

    elif choice == "3":
        national_code = input("Enter the national code...")

        User = tinydb.Query()
        result = db.search(User.national_code == national_code)
         
        if not result:
            print("Customer not found...") 
        else:
            for i in result :
                print("*-*"*13)
                print(f"{'*'*10} CUSTOMER INFORMATION {'*'*8}")    
                print("*-*"*13)

                print("=="*20)
                print(f"{'*'*10} Name: {i['name']} {'*'*14}")
                print(f"{'*'*10} Family: {i['family']} {'*'*15}")
                print(f"{'*'*10} Phone: {i['phone']} {'*'*10}")
                print(f"{'*'*10} Balance: {i['balance']} {'*'*15}")
                print("=="*20)

    elif choice == "4":
        national_code = input("Enter the national code...")

        User = tinydb.Query()
        result = db.search(User.national_code == national_code)

        if not result:
              print("Customer not found...") 
    
        else:
            print('*-*'*20)
            amount =input("Enter the amount: ")

            while not amount.isdigit() or int(amount) <= 0:
                amount = input("Enter the amount: ")
            amount = int (amount)    

            for i in result:
                
                balance = i["balance"]
                jam = amount + balance
                

                db.update({"balance":jam }, User.national_code == national_code)

                print(f"New balance: {jam}")
                
                print('*-*'*20)
                print(f"{'*-*'*5} Balance increased successfully {'*-*'*4} ")
                print('*-*'*20)     
                
    elif choice == "5":
        national_code = input("Enter the national code...")
        User = tinydb.Query()
        result = db.search(User.national_code == national_code)

        if not result:
            print("Customer not found...") 
    
        else:
            print('*-*'*20)
            amount = input("Enter the amount: ")

            while not amount.isdigit() or int(amount) <= 0:
                 amount = input("Enter the amount: ")
            amount = int(amount)

            for a in result:
                balance = a["balance"]
                if balance >= amount:
                    new_balance = balance - amount
                    db.update({"balance":new_balance }, User.national_code == national_code)
                    print(F"New balance: {new_balance}")

                    print('*-*'*20)
                    print(f"{'*-*'*5} ...Balance decreased successfully... {'*-*'*4} ")
                    print('*-*'*20)

                else:
                    print('*-*'*20)
                    print(f"{'*-*'*5} Insufficient balance {'*-*'*8} ")
                    print('*-*'*20)

    elif choice == "6":
        national_code = input("Enter the national code...")
        User = tinydb.Query()
        result = db.search(User.national_code == national_code)

        if not result:
            print("Customer not found...") 
        else:
            while True:
                print("--"*10) 
                print("1.name")
                print("2.family")
                print("3.phone")
                print("4.Edit all information")
                print("5.Exit")
                print("--"*10)
                edit_choice = input("Enter the number...")
                if edit_choice == "1":
                    print("*-*"*10)
                    new_name = input("Enter the new name...")
                    print("*-*"*10)
                    User = tinydb.Query()
                    result = db.update({"name" : new_name},User.national_code == national_code  )
                    print("*-*"*10)
                    print(f"{'*'*10} Name updated successfully {'*'*10}")    
                    print("*-*"*10)

                elif edit_choice == "2":
                    print("*-*"*10)
                    new_family = input("Enter the new family...")
                    print("*-*"*10)
                    User = tinydb.Query()
                    result = db.update({"family" : new_family},User.national_code == national_code  )
                    print("*-*"*10)
                    print(f"{'*'*10} Family updated successfully {'*'*10}")    
                    print("*-*"*10)
                    
                elif edit_choice == "3":
                    print("*-*"*10)
                    new_phone = input("Enter the new phone...")
                    print("*-*"*10)
                    User = tinydb.Query()
                    result = db.update({"phone" : new_phone},User.national_code == national_code  )
                    print("*-*"*10)
                    print(f"{'*'*10} phone updated successfully {'*'*10}")    
                    print("*-*"*10)
                    
                elif edit_choice == "4":
                    print("*-*"*10)
                    new_name = input("Enter the new name: ")
                    new_family = input("Enter the new family: ")
                    new_phone = input("Enter the new phone: ")
                    print("*-*"*10)
                    db.update({
                        "name": new_name,
                        "family": new_family,
                        "phone": new_phone
                        }, User.national_code == national_code)
                   
                    print("*-*"*10)
                    print(f"{'*'*10} The update was successful {  '*'*10}")    
                    print("*-*"*10)


                elif edit_choice == "5":
                    print("*-*"*10)
                    print(f"{'*'*10} Returning to main menu... {'*'*10}")    
                    print("*-*"*10)
                    break
                else:
                    print("*-*"*10)
                    print(f"{'*'*10} Invalid option! {'*'*10}")
                    print("*-*"*10)
                  
    elif choice =="7":
        print("*-*"*10)
        print(f"{'*' *10} GoodBye ♥ {'*' *10}")
        print("*-*"*10)
        break
    else:
        print("*-*"*10)
        print(f"{'*'*10} Invalid option! {'*'*10}")    
        print("*-*"*10)
             
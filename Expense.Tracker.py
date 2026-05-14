#Project
#Expense Tracker Project in Python
Expenseslist = [] # list of expense in form of dictionary

print("Welcome to the Expense Tracker!")

while True:
    print("^= Menu =^")
    print("1. Add Expense") 
    print("2. View Expense") #View all the expense added by you/User
    print("3. Total Expense ") #Total Amount of Expense
    print("4. Exit")

    choice = int(input("Enter Your Choice: "))

    #1. Add Expense
    
    if choice == 1:
        date = input("Enter Your Date: ")
        category = input("Enter category: ")
        Description = input("Enter any Special note: ")
        Amount = float(input("Enter Amount: "))

        expense = {
            "date": date,
            "category": category,
            "Description": Description,
            "Amount": Amount
        }

        Expenseslist.append(expense)

        print("\nYour Expense added successfully!!")

    #2. View Expense
    elif choice == 2:
        if len(Expenseslist) == 0:
            print("\nNo Expense Added")
        else:
            print("== View Expense ==")
            count = 1
            for each_expense in Expenseslist:
                print(f"Expense{count} -- {each_expense['date']}, {each_expense['category']}, {each_expense['Description']}, {each_expense['Amount']}")
                count += 1



    #3 Total Expense
    elif choice == 3:
        total_expense = 0
        for expense in Expenseslist:
            total_expense += expense["Amount"]

        print(f"Total Expense: {total_expense}")


    #4 Exit
    elif choice == 4:
        print("Thank you for using the Expense Tracker. Goodbye!")
        break

    else:
        print("Invalid Choice. Please Try Again.")   

    
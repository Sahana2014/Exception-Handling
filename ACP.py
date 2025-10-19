def calculate_due_amount():
    # Get the total bill amount from the user
    bill_amount = float(input("Enter the total bill amount: "))
    
    # Get the payment made by the customer
    payment = float(input("Enter the amount paid by the customer: "))

    # Calculate and display the due or change
    if payment < bill_amount:
        due = bill_amount - payment 
        print("The due amount is:", due) 
    elif payment > bill_amount:
        change = payment - bill_amount
        print("Extra payment! Return change:", change)
    else:
        print("Bill fully paid. No due amount.")

# Call the function
calculate_due_amount()
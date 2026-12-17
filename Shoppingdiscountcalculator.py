
print("==============================")
print("   SHOPPING DISCOUNT CALCULATOR")
print("==============================")

valid = False

while not valid:

    try:

        bill_amount = float(input("Enter the original bill amount: £"))
        discount_rate = float(input("Enter the discount percentage: "))
        people = int(input("Enter the number of people sharing: "))

        discount = bill_amount * discount_rate / 100
        final_bill = bill_amount - discount

        amount_per_person = final_bill / people

    except ValueError:
        print("Error: Please enter numbers only.")

    except ZeroDivisionError:
        print("Error: The number of people cannot be zero.")

    else:
        print("------------------------------")
        print(f"Discount amount: £{discount:.2f}")
        print(f"Final bill: £{final_bill:.2f}")
        print(f"Each person pays: £{amount_per_person:.2f}")
        valid = True

    finally:
        print("Attempt completed.")

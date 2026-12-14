def calculate_due_amount(total_bill, amount_paid):
  # Calculate the remaining balance
  return total_bill - amount_paid
  


# Get input from the user
bill = float(input("Enter the total bill amount: "))
paid = float(input("Enter the amount paid by the customer: "))

# Call the function and store the returned value
remaining_due = calculate_due_amount(bill, paid)

# Display the result
if remaining_due > 0:
  print(f"Customer due amount: {remaining_due:.2f}")
elif remaining_due == 0:
  print("The bill is fully paid. Due amount: 0.00")
else:
  print(f"Overpaid! Change to return to customer: {abs(remaining_due):.2f}")
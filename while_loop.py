'''
i = 1
while i <= 5:
  print(i)
  i += 1


balance = 6000
while True:
  print("======atm  menu======")
  print("1.Deposit")
  print("2.Withdraw")
  print("3.Check Balance")
  print("4.Exit")
  choice = int(input("Enter your choice:"))
  if choice == 1:
    amount = int(input("Enter amount to depostit:"))
    balance += amount
    print("Current balance", balance)

  elif choice ==2:
    amount = int(input("Enter amount to withdraw:'"))
    if amount <= balance:
      balance -= amount
      print(f"Withdraw amount : {amount} \n remaining balance :{balance}")
    else:
      print("Insufficient funds")

  elif choice == 3:
    print("Current balance:", balance)
  elif choice == 4:
    print("Thank you for using our ATM. Goodbye!")
    break
  else:
    print("Invalid choice. Please try again.")

'''



text = "hello world"
vowels = "aeiou"
for i in text:
  if i in vowels:
    print(f'Vowels are: {i}')




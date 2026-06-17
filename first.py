#print("Hello")


'''
this is multliline comment
'''

'''# this is casting
a = int(input("Enter your number:"))
b = int(input("Enter your number:"))
c = a*b 
#c = a*b 

#print(f' Multiplication of {a} and {b} : {c}')
print(f'{a} * {b} = {c}')
'''


'''num1 = int(input("Enter your number:"))
num2 = int(input("Enter your number:"))
print(f'{num1} + {num2} = {num1 + num2}')
'''
'''
name = input("Enter your name:")
age = int(input("Enter your age:"))
city = input("Enter your city:")
favorite_subject = input("Enter your favorite subject:")
print(f'Name of person : {name} .\n Age of person : {age}. \nCity of person :{city}. \nFvorite subject of person : {favorite_subject}.')
'''

'''
name = "Simona"
age = 20
islogin = True
x= 10.200
print(type(name))
print(type(age))
print(type(islogin))
print(type(x))
'''

'''
num1 = int(input('Enter a number:'))
num2 = int(input('Enter a number:'))
sum=num1 + num2
print(f'The sum of two numbers:{sum}')


num1 = 12
num2 = 5
mul = num1*num2
print(f' Product of {num1} and {num2}: {mul}')

num1 = int(input('Enter a number:'))
num2 = int(input('Enter a number:'))
remainder = num1%num2
print(remainder)



2**5

a = 2
b = 5
c= 2**5
print(c)



username = input('Enter your username:')
password = int(input('Enter your password:'))

if username=='admin' and password ==123:
  print('Login successful')

else:
  print("Invalid uername or password")




total_amount = 6000
withdraw_amount = int(input("Enter amount to withdraw:"))
pin = int(input("Enter your pin:"))

if pin ==1234:
  if withdraw_amount <= total_amount:
    print(f'Withdrawal succcessful:{total_amount - withdraw_amount }')

  else:
    print("Insufficant balance")

else:
  print('Invalid Pin')



username = input('Enter your username:')
units = int(input('Enter number of units consumed:'))
rate = 10
bill = units * rate
if units < 20:
  print('Free')
elif units >= 20 and units <=30:
  rate = 10
  bill = (rate * 13/100)
  print(f'Your bill is : {bill}')
elif units > 30 and units <=50:
  rate = 10
  bill = rate+ (rate * 13/100)
  print(f'Your bill is : {bill}')
else:
  print('Invalid units')

'''
for i in range(4, 0 , -1):
  print('*' * i)
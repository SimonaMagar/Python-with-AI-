'''
for a in range(2,10,2):
  print(a)
  

products = ["laptop", "phone", "Keyboard"]

for items in products:
  print(items)

name = "Simona"
for b in name:
  print(b)


for i in range(5, 0 , -1):
  print('*'* i )



n = 5
for i in range(n):
  print('&' * n )

# print number fromm 1-100
for i in range(1, 101):
  print(i)


#print even number from 100

for i in range(1, 101):
  if i% 2 ==0:
    print(f'Even numbers are: {i}')



# Sum of  odd number from 1- 100
sum= 0
for i in range(1,20):
  if i % 2 != 0:
    sum += i
    print(f'Odd Numbers:{i}')
    print(f'Sum of Odd numbers are: {sum}')


'''
  #Sum of even numbers
sum = 0
for i in range(1, 20):
  if i% 2 ==0:
    sum += i
    print(f'Even numbers are: {i}')
    print(  f'Sum of Even numbers are: {sum}')
'''

'''
# Multiplication table of numbers
num = int(input('Enter a number:'))
for i in range(1, 11):
  mul = num * i
  print(f'{num} * {i} = {mul}')




numbers = [12,21, 3,14, 50]
greates = numbers[0]
for num in numbers:
  if num > greatest:

    greatest = num

print(f'Greatest number is: {greatest}')



# Check Plindrome number

num = int(input("Enter a number: "))

original = num
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

if original == reverse:
    print("Palindrome")
else:
    print("Not a palindrome")
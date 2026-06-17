'''
x = int(input('Enter your age:'))
if x> 18:
  print('You are allow to enter in club')

else:
  print('you are not allow to enter in club')
'''

'''
num1 = int(input('Enter your number:'))
if num1>0:
  print('Positive number')

elif num1 < 0:
  print('Negative number')

elif num1 == 0:
  print('Zero')

else:
  print('Invalid number')

#ODD and Even
num2 = int(input('Enter a number:'))
if num2%2 ==0:
  print('Even NUmber')
else:
  print('Odd Number')

'''
'''
# Largest number
num1 = int(input('Enter your number:'))
num2 = int(input('Enter your number:'))
if num1 > num2:
  print(f'{num1} is the largest number')

else:
  print(f'{num2} is the largest number')


'''

# Concatenate ->String are immutable
'''
name = "Simona"
lastname = "Magar"
print(name + ''+lastname)
print('i' in name)
print(name[0])



desc = 'i love java'
new = desc.replace('java','Python')
print(new)
'''
# text = "python"
# print(text.center(20, '='))
# print(text[::-1])
# print(text[2:6:1])
# print(text[-2])

i = input('Enter your name:')
for i in range(10):

  print(i)


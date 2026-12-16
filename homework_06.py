data = "test123"
for i in data:
    print (i)

data = "automation"
vowels = ['a', 'e', 'i', 'o', 'u', 'y']
count_vowels = 0

for elements in data:
    if elements in vowels:
        count_vowels += 1   # счетчик

print(count_vowels)

for i in range(1, 11):
   if i % 3 == 0:
        continue
print(i)

sum = 0
for i in range(1, 101):
    sum = sum + i
print(sum)

a = input ('Введите строку')

sim = str
for sim in a:
    if sim == '@':
        print("Есть@")
        break
else:
    print("Нет@")

a = input ('Введите текст')
for sim in a:
    print(sim.upper(), end = '')

c = input("Введите пароль")

while c != "admin":
    print ("Введите правильный пароль")
    c = input("Введите пароль")

i = 10
while i >= 0:
    print(i)
    i -= 1

i = 0
while i <= 10:
    num = int(input("Введите число"))
    i += 1
    if num > 10:
        print("программа принимает до 10")

c = input ('Введите слова')
sl = c.split()
count = 0
for word in sl:
    count +=1
print (count)


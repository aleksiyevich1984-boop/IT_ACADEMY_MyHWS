for i in range(1, 21): #14
  print(i)
  if i == 15:
    break

data = "abc" #8
data.split()
for index, data in enumerate(data, start = 1):
    print (index,data)

a = input ('Введите тестовые названия: ').split() #3
b = "TestCase:"
a = [b + elements for elements in a]
print(a)

browsers = input ('Введите интернет браузеры: ').split() #7
operation_s = input ('Введите операционные системы: ').split()
kombination = [f"{browser} {os}" for browser in browsers for os in operation_s]

print(kombination)

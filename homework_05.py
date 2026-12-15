fullname = "Иванов Иван Иванович"
fio = fullname.split()
result = fio[0] + " " + fio[1][0] + "." + fio[2][0] + "."
print(result)

lst = "We are python learners"
text = lst.split()
count = len(text)
print(count)
revers = lst[::-1]
print(revers)

lst = "We are python learners"
a = lst.replace(" ", '')
print(a)

lst = "We are python learners"
a = lst.replace("e", "*")
print(a)

name = "Alena"
age = 42
growth = 1.60
subscription_status = False
print('Имя = ', name, type(name))
print('Возраст = ', age, type(age))
print('Рост = ', growth, type(growth))
print('Статус подписки = ', subscription_status, type(subscription_status))

coffee_price = 250
croissant_price = 180
coffee_count = 2
croissant_count = 3
discount = 0.1
coffee_total = coffee_price * coffee_count
print(coffee_total)
croissant_total = croissant_price * croissant_count
print(croissant_total)
total = (coffee_total + croissant_total) - (coffee_total + croissant_total) * discount
print(total)

num_1 = "15"
num_2 = "4.5"
a = int(num_1)
b = float(num_2)
sum = a + b
print(sum)


shopping_list = ["молоко", "хлеб", "яблоки", "сыр"]
print("Первый элемент: ", shopping_list[0])
print("Последний элемент: ", shopping_list[-1])


shopping_list = ["молоко", "хлеб", "яблоки", "сыр"]
shopping_list.insert(1,"батон")
shopping_list.remove("хлеб")
print(shopping_list)

shopping_list = ["молоко", "хлеб", "яблоки", "сыр"]
shopping_list.append("кофе")
print(shopping_list)

guests = ["Анна", "Иван", "Анна", "Олег", "Иван", "Мария"]
guests = set
set = {'Анна', 'Иван', 'Анна', 'Олег', 'Иван', 'Мария'}
print(set)
print(len(set))

product = dict()
product['brend'] = 'iphone'
product['model'] = '17Pro'
product['price'] = '3500'
product['in_stock'] = 'True'
print(product['model'], product['price'])
product['color'] = 'black'
print(product)



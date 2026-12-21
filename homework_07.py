
test_results = [         #2.1
    {"name": "login_test", "status": "passed", "duration": 2.1},
    {"name": "payment_test", "status": "failed", "duration": 3.5},
    {"name": "logout_test", "status": "passed", "duration": 1.2}
]
passed_tests = list(filter(lambda test_results: test_results['status'] == 'passed', test_results))
print([name["name"] for name in passed_tests])

tests = [            #2.2
    {"name": "complex_test", "duration": 5.2},
    {"name": "simple_test", "duration": 1.1},
    {"name": "medium_test", "duration": 3.4}
]
tests.sort(key=lambda times: times["duration"])
print("Тесты по времени выполнения:", tests)


emails = ["test@gmail.com", "invalid-email", "user@company.ru", "no@domain"]   #2.3
tr_email = lambda emails : '@' in emails and (emails.endswith ('.com') or emails.endswith('.ru'))
valid_emails = list(filter(tr_email, emails))
print("Валидные email:", valid_emails)

def apply_test_check(check_func, test_results): #3.1
    passed_count = 0
    for count in test_results:
        if check_func(count):
            passed_count += 1
    return passed_count

test_results = [
    {"status": "passed"}, {"status": "failed"}, {"status": "passed"}
]

result = apply_test_check(lambda count: count ["status"] == "passed", test_results)
print(f"Прошло тестов: {result}")

def filter_logs(logs, filter_func):   #3.2
    return [log for log in logs if filter_func(log)]

logs = [
    {"level": "INFO", "message": "Test started"},
    {"level": "ERROR", "message": "Login failed"},
    {"level": "WARNING", "message": "Timeout occurred"}
]

error_logs = filter_logs(logs, lambda log: log["level"] == "ERROR")
print("Ошибки:", error_logs)


def generate_report(title, *args, format="html", **kwargs): #4.1
    print("Отчет:", title)
    print("Формат:", format)
    print("Тесты:", *args)
    print("author:", kwargs)

generate_report("Daily Report", "test1,", "test2,", "test3", format = "pdf", author = "Tester")


n1 = input('Введите первое число: ')                 #1
n2 = input('Введите второе число: ')
operation = input('Выберите операцию (Введите +, -, * или /): ')
n1 = float(n1)
n2 = float(n2)
if operation == '+':
    print('Вы выбрали сложение, результат: ', n1 + n2)
elif operation == '-':
    print('Вы выбрали вычитание, результат:', n1 - n2)
elif operation == '*':
    print('Вы выбрали умножение, результат:', n1 * n2)
elif operation == '/':
    if n2 != 0:
        print('Вы выбрали деление, результат:', n1 / n2)
    else:
        print('На 0 делить нельзя')
elif operation == '**':
    print('Вы выбрали возведение в степень, результат:', n1 ** n2)
else:
    print ('Ввод некорректных данных, результат: None')




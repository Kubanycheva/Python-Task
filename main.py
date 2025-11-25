# def change_numbers(numbers):
#     new_list = []
#     for i in range(len(numbers)):
#         if i == 0:
#             new_list.append(0)
#         else:
#             new_list.append(numbers[i] * i)
#     return new_list
# print(change_numbers([4, 5, 2, 7, 8]))
# #8 10, 4, 14
from contextlib import redirect_stderr


# cars = ['audi', 'honda', 'bmw', 'mers']
#
# def check(car_name):
#     if car_name in cars:
#         return cars.index(car_name)
#     else:
#         return 'jok'
# print(check('camry'))

#
# number = int(input('san jaz: '))
# for i in range(1, 11):
#     print(f'{number} * {i} = {i * number}')


# while True:
#     num1 = int(input('san jaz: '))
#     num2 = int(input('san jaz: '))
#     znak = input('+ - * /: ')
#     if znak == '+':
#         print(num1 + num2)
#     elif znak == '-':
#         print(num1 - num2)
#     elif znak == '*':
#         print(num1 * num2)
#     elif znak == '/':
#         print(num1 / num2)
#     elif znak == 'q':
#         break
#     else:
#         print('Error')



# word = str(input('Soz jaz: '))
# if word == word[::-1]:
#     print('Palindrom')
# else:
#     print('Palindrom emes')

# def check_word(words):
#     if words == words[::-1]:
#         print('Palindrom')
#     else:
#         print('Palindrom emes')
#
# check_word('ata')

# numbers = [4, 5, 2, 5, 0, 5]
#
# new_number = int(input('san jaz: '))
# if new_number in numbers:
#     print('bar')
# else:
#     print('jok')

# cars = ['tesla', 'byd', 'audi', 'mers', 'bmw']
# car = str(input('write of the car: '))
# if car in cars:
#     cars.remove(car)
#     print(cars)
# else:
#     print('no')

# names = ['adina', 'liliya', 'adilet', 'yiman', 'yryskeldi']
# i = int(input('index of name: '))
# if names[i] in names:
#     names.pop(i)
#     print(names)
# else:
#     print(names)

# cars = ['porshe', 'bmw', 'camry', 'tayota', 'mers']
# car = input('name of car: ').lower()
# if car in cars:
#     cars.remove(car)
#     print(cars)
# else:
#     print('no')

# cars = ['tesla', 'mers', 'audi', 'mers', 'audi', 'audi', 'audi', ]
# car = input('soz jaz: ')
# if car in cars:
#     total = cars.index(car)
#     print(total)
# else:
#     print('jok')
#
# word = input('words: ').split()
# total = len(word[-1])
# print(f'sozdun uzundugu {total}')


#
# a = input('words: ').split()
# total = len(a[-1])
# print(f'создун узундугу {total}')

# def my_box(a, *args):
#     print("Главная конфета:", a)
#     print("Лишние конфеты:", args)
#
# my_box(1, 2, 3, 4)

# def my_box(a, **kwargs):
#     print("Главная конфета:", a)
#     print("Именные конфеты:", kwargs)
#
# my_box(1, x=5, y=6)


#
# def multiply_by_index(numbers):
#     result = []
#     for i, num in enumerate(numbers):
#         result.append(num * i)
#     return result
# print(multiply_by_index([1, 2, 3, 4, 5]))
# # Ожидаемый результат: [0, 2, 6, 12, 20]


# class Book:
#     def __init__(self, title, author):
#         self.title = title
#         self.author = author
#
# book = Book('Python Basics', 'John Doe')
# print(book.title)
# print(book.author)

# def reverse_string(words):
#     return words[::-1]
# print(reverse_string('Python Java'))



# Напишите функцию `unique_elements`, которая принимает список и возвращает новый список,
# содержащий только уникальные элементы исходного списка.

# Пример использования:
# unique_elements([1, 2, 2, 3, 4, 4, 5])
# Ожидаемый результат: [1, 2, 3, 4, 5]

# def unique_elements(numbers):
#     return list(set(numbers))
#
# print(unique_elements([1, 2, 2, 3, 4, 4, 5]))


# def calculate_average(numbers):
#     if len(numbers) == 0:
#         return 0
#     return sum(numbers) / len(numbers)
# print(calculate_average([]))
#


# def is_prime(numbers):
#     return numbers % 2 !=0
# print(is_prime(2))



# Напишите функцию `common_elements`, которая принимает два списка и возвращает новый список,
# содержащий общие элементы из обоих списков.

# Пример использования:
# common_elements([1, 2, 3], [3, 4, 5])
# Ожидаемый результат: [3]

# def common_elements(list1, list2):
#     return list(set(list1) & set(list2))
# print(common_elements([3, 4, 5], [5, 6, 7]))


# Напишите функцию `find_largest`, которая принимает список чисел и возвращает наибольшее число из списка.

# Пример использования:
# find_largest([3, 8, 1, 6, 4, 2])
# Ожидаемый результат: 8
#
# def find_largest(numbers):
#     return max(numbers)
# print(find_largest([3, 4, 5, 6, 10]))

# Напишите функцию `is_palindrome`, которая принимает строку и возвращает True, если она является палиндромом, и False в противном случае.

# Пример использования:
# is_palindrome("radar")
# Ожидаемый результат: True

# def is_palindrome(words):
#     return words == words[::-1]
# print(is_palindrome('ata'))
# print(is_palindrome('python'))



# Напишите функцию `multiply_by_index`, которая принимает список чисел и возвращает новый список,
# в котором каждый элемент умножен на свой индекс.

# Пример использования:
# multiply_by_index([1, 2, 3, 4, 5])
# Ожидаемый результат: [0, 2, 6, 12, 20]



# def add_index(numbers):
#     list = []
#     for i, num in enumerate(numbers):
#         list.append(i + num)
#     return list
# print(add_index([1, 2, 3, 4, 5]))

# def square_times_index(numbers):
#     result = []
#     for i, num in enumerate(numbers):
#         result.append(i * (num ** 2))
#     return result
# print(square_times_index([1, 2, 3, 4]))

# def even_index_elements(numbers):
#     list = []
#     for i, num in enumerate(numbers):
#         if i % 2 == 0:
#             list.append(num)
#     return list
# print(even_index_elements([10, 20, 30, 40, 50]))













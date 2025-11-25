# def reverse_string(words):
#     return words[::-1]
# print(reverse_string('Python'))


# def multiply_by_index(numbers):
#     list = []
#     for i, num in enumerate(numbers):
#         list.append(i * num)
#     return list
# print(multiply_by_index([1, 2, 3, 4, 5]))
#

# def unique_elements(numbers):
#     return list(set(numbers))
# print(unique_elements([1, 2, 2, 3, 4, 4, 5]))

# def calculate_average(numbers):
#     total = sum(numbers) #15
#     count = len(numbers) #5
#     return total / count
# print(calculate_average([1, 2, 3, 4, 5]))

# def calculate_average(numbers):
#     if len(numbers) == 0:
#         return 0
#     return sum(numbers) / len(numbers)
# print(calculate_average([1, 2, 3, 4, 5]))


# def is_prime(numbers):
#     return numbers % 2 !=0
# print(is_prime(2))

#
# def common_elements(list1, list2):
#     return list(set(list1) & set(list2))
# print(common_elements([1, 2, 3], [3, 4, 5]))

# def find_larges(numbers):
#     return max(numbers)
# print(find_larges([3, 4, 5, 2, 8]))

# def is_palindrome(words):
#     return words == words[::-1]
# print(is_palindrome('liliya'))

#
# def remove_duplicates(numbers):
#     return list(set(numbers))
# print(remove_duplicates([1, 2, 2, 3, 3, 4, 4, 1]))

# def is_prime(numbers):
#     return numbers % 2 !=0
# print(is_prime(2))
#
# def merge_lists(list1, list2):
#     list = list1 + list2
#     list.sort()
#     return list
# print(merge_lists([1, 3, 2], [5, 4, 6]))





# def count_unique_words(text):
#     new_text = text.split()
#     unique_words = set(new_text)
#     return len(unique_words)
# print(count_unique_words("Это пример текста для проверки функции Текст текст текст"))

# def find_max(lst):
#     if not lst:
#         return None
#     maximum = lst[0]
#     for num in lst:
#         if num > maximum:
#             maximum = num
#     return maximum
# print(find_max([2, 3, 5, 12]))

# def count_occurrences(lst, target):
#     return lst.count(target)
# numbers = [1, 2, 3, 4, 2, 5, 2, 6]
# target_value = 3
# result = count_occurrences(numbers, target_value)
# print(f"Количество вхождений {target_value}: {result}")


# def count_words(text):
#     words = text.split()
#     return len(words)
# text_new = "Python is a versatile programming language"
# word_count = count_words(text_new)
# print("Количество слов в строке:", word_count)


# def reverse_list(lst):
#     lst.reverse()
#     return lst
# print(reverse_list([1, 2, 3, 4]))

# def are_anagrams(word1, word2):
#     return sorted(word1) == sorted(word2)
#
# result = are_anagrams("listen", "silent")
# print(f"Слова 'listen' и 'silent' являются анаграммами: {result}")


# def find_max(numbers):
#     if not numbers:
#         return None
#     maximum = numbers[0]
#     for num in numbers:
#         if num > maximum:
#             maximum = num
#     return maximum
# print(find_max([1, 2]))

# def count_occurrences(lst, targe):
#     return lst.count(targe)
# numbers = [1, 2, 3, 4, 2, 5, 2, 6]
# target_value = 6
# result = count_occurrences(numbers, target_value)
# print(f"Количество вхождений {target_value}: {result}")
















def count_unique_words(text):
    new_text = text.split()
    unique_words = set(new_text)
    return len(unique_words)
print(count_unique_words('Это пример текста для проверки функции. Текст, текст. текст'))


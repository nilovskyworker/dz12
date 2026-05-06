import random
import time
import bisect

print("Задача 1: Сравнение поисков")
numbers = [random.randint(1, 1000000) for _ in range(1000000)]
target = numbers[random.randint(0, 999999)]

start = time.time()
for i in range(len(numbers)):
    if numbers[i] == target:
        linear_index = i
        break
linear_time = time.time() - start

start = time.time()
numbers_sorted = sorted(numbers)
binary_start = time.time()
left, right = 0, len(numbers_sorted) - 1
binary_index = -1
while left <= right:
    mid = (left + right) // 2
    if numbers_sorted[mid] == target:
        binary_index = mid
        break
    elif numbers_sorted[mid] < target:
        left = mid + 1
    else:
        right = mid - 1
binary_time = time.time() - binary_start

print(f"Линейный поиск: {linear_time:.6f} сек")
print(f"Бинарный поиск: {binary_time:.6f} сек")

print("\nЗадача 2: Своя сортировка vs встроенная")
numbers2 = [random.randint(1, 10000) for _ in range(10000)]
numbers_copy = numbers2.copy()

start = time.time()
n = len(numbers2)
for i in range(n - 1):
    for j in range(n - 1 - i):
        if numbers2[j] > numbers2[j + 1]:
            numbers2[j], numbers2[j + 1] = numbers2[j + 1], numbers2[j]
bubble_time = time.time() - start

start = time.time()
sorted(numbers_copy)
builtin_time = time.time() - start

print(f"Сортировка пузырьком: {bubble_time:.6f} сек")
print(f"Встроенная сортировка: {builtin_time:.6f} сек")

print("\nЗадача 3: Поиск студента")
students = [
    ("Иванов", "Группа А", 4.5),
    ("Петров", "Группа Б", 4.2),
    ("Сидоров", "Группа А", 3.8),
    ("Козлов", "Группа В", 4.9),
    ("Соколова", "Группа Б", 4.7),
    ("Михайлов", "Группа В", 3.5),
    ("Федорова", "Группа А", 4.3),
    ("Николаев", "Группа Б", 4.1)
]

search_name = "Сидоров"
start = time.time()
found_student = None
for student in students:
    if student[0] == search_name:
        found_student = student
        break
linear_search_time = time.time() - start
print(f"Поиск по имени '{search_name}': {linear_search_time:.8f} сек")
if found_student:
    print(f"Найден: {found_student}")

students_by_score = sorted(students, key=lambda x: x[2])
search_score = 4.5
start = time.time()
left, right = 0, len(students_by_score) - 1
binary_student = None
while left <= right:
    mid = (left + right) // 2
    if students_by_score[mid][2] == search_score:
        binary_student = students_by_score[mid]
        break
    elif students_by_score[mid][2] < search_score:
        left = mid + 1
    else:
        right = mid - 1
binary_search_time = time.time() - start
print(f"Бинарный поиск по баллу {search_score}: {binary_search_time:.8f} сек")
if binary_student:
    print(f"Найден: {binary_student}")
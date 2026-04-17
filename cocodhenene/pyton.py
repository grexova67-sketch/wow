# 1. Прямой счёт 
# print("=" * 30)
# print("Прямой счёт")
# print("=" * 30)
# N = int(input("Введите число N: "))
# for i in range(1, N + 1):
#     print(i)

# print("\n" + "=" * 30)

# # 2. Обратный отсчёт 
# print("Обратный отсчёт")
# print("=" * 30)
# N = int(input("Введите число N: "))
# while N > 0:
#     print(N)
#     N -= 1

# print("\n" + "=" * 30)


# # 3. Чётные числа с шагом (for)
# print(" Чётные числа от 2 до 20")
# print("=" * 30)
# for i in range(2, 21, 2):
#     print(i)

# total_sum = 0



# # 4. Сумма до нуля (while)
# total = 0
# while True:
#     num = int(input())
#     if num == 0:
#         break
#     total += num
# print(total)



# # 5. Таблица умножения 10×10 (for вложенный)
for i in range(1, 11):
    for j in range(1, 11):
        print(f"{i} × {j} = {i * j}")



# # 6. Угадай число (while + break / continue)
# secret = 42
# attempts = 0
# while True:
#     guess = int(input())
#     attempts += 1
#     if guess < secret:
#         print("Больше")
#     elif guess > secret:
#         print("Меньше")
#     else:
#         print("Победа!")
#         break
# print(attempts)

# # 7. Подсчёт гласных (for + строки)
# vowels = "aeiouyаеёиоуыэюяAEIOUYАЕЁИОУЫЭЮЯ"
# text = input()
# count = 0
# for ch in text:
#     if ch in vowels:
#         count += 1
# print(count)

# # 8. Факториал без готовых функций
# N = int(input())
# result = 1
# for i in range(1, N + 1):
#     result *= i
# print(result)

# # 9. Поиск максимума без max() (for)
# numbers = [12, -5, 0, 44, 23]
# max_num = numbers[0]
# for num in numbers:
#     if num > max_num:
#         max_num = num
# print(max_num)

# # 10. Последовательность Фибоначчи (while)
# N = int(input())
# a, b = 0, 1
# count = 0
# while count < N:
#     print(a)
#     a, b = b, a + b
#     count += 1
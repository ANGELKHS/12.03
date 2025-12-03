def factorial(num):
    result = 1
    for i in range(1, num + 1):
        result *= i
    return result

n = int(input("0보다 큰 정수를 입력하세요: "))
print(f"{n}! =", factorial(n))

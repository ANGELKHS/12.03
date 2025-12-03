def print_odd(num):
    for i in range(1, num + 1, 2):
        print(i, end=' ')

n = int(input("양수를 입력하세요: "))
print_odd(n)

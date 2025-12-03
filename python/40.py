def print_multiple_of_3(num):
    for i in range(3, num + 1, 3):
        print(i, end=' ')

n = int(input("숫자를 입력하세요: "))
print_multiple_of_3(n)

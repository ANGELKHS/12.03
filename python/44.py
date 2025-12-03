def sum_condition():
    total = 0
    for i in range(20, 91):
        for j in range(20, 91):
            if i + j >= 30:
                total += (i + j)
    return total

print("조건을 만족하는 모든 합:", sum_condition())

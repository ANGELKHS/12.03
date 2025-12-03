def cumulative_sum(lst):
    result = []
    total = 0
    for v in lst:
        total += v
        result.append(total)
    return result

a = [1, 2, 3, 4, 5]
print("누적 합:", cumulative_sum(a))

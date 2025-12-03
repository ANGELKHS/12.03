def get_max_min(a, b, c, d):
    max_val = max(a, b, c, d)
    min_val = min(a, b, c, d)
    return max_val, min_val

scores = []
for i in range(4):
    scores.append(int(input(f"{i+1}번째 숫자 입력: ")))

result = get_max_min(scores[0], scores[1], scores[2], scores[3])
print("최댓값:", result[0], "최솟값:", result[1])

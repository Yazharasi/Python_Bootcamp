student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86, 55, 91, 64, 89]
print(range(1, 10))


print(sum(student_scores))

total = 0
for score in student_scores:
    total += score
print(f"The total sum is: {total}")

print (max(student_scores))
print(min(student_scores))

max_value = student_scores[0]
for score in student_scores:
    if score > max_value:
        max_value = score
print(f"The max value is: {max_value}")
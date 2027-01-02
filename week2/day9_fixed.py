# Fixed version
def average(marks):
    total = 0
    for i in range(len(marks)):
        total += marks[i]
    return total / len(marks) if marks else 0


print("Average:", average([60, 70, 80]))

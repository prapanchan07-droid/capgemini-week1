# Deliberately broken: 3 bugs. Goal: print the average of the marks.
def average(marks):
    total = 0
    for i in range(1, len(marks)):
        total = marks[i]
    return total / len(marks)


print("Average:", average([60, 70, 80]))

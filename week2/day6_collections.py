marks = [72, 88, 95, 60, 88]
print("Largest:", max(marks))
print("Reversed:", marks[::-1])
print("Unique:", sorted(set(marks)))
word = "sparkathon"
counts = {}
for ch in word:
    counts[ch] = counts.get(ch, 0) + 1
print("Letter counts:", counts)

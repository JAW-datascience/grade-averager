data = [
    [45, 80, 70],   # Student 1
    [60, 60, 90],   # Student 2
    [30, 70, 50],   # Student 3
]

# Transform: normalize each subject to 0-1 scale
num_subjects = len(data[0])
max_values = [max(row[i] for row in data) for i in range(num_subjects)]

normalized_data = [
    [row[i] / max_values[i] for i in range(num_subjects)]
    for row in data
]

# Compute average per student
averages = [sum(row)/num_subjects for row in normalized_data]

# Print results
for i, avg in enumerate(averages, 1):
    print(f"Student {i} average by row: {avg:.4f}")
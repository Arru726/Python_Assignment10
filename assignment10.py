computer_parts = ("CPU", "Monitor", "Keyboard", "Mouse")
print("Initial Computer Parts:")
for part in computer_parts:
    print(part)

print("Number of parts in first tuple:", len(computer_parts))

more_parts = ("Printer", "Scanner", "Webcam")
print("Additional Parts:")
for part in more_parts:
    print(part)

print("Number of parts in second tuple:", len(more_parts))

combined_tuple = computer_parts + more_parts
print("Combined Tuple of All Parts:")
for part in combined_tuple:
    print(part)

print("Total number of parts after combining:", len(combined_tuple))

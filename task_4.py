filename = input("Enter filename: ")

try:
    with open(filename, "r") as file:
        lines = file.readlines()

except FileNotFoundError:
    print("Error: File not found.")

except PermissionError:
    print("Error: Permission denied.")

else:
    print(lines[0].strip())
    print(lines[1].strip())
    print(lines[2].strip())

finally:
    print("File operation attempted.")

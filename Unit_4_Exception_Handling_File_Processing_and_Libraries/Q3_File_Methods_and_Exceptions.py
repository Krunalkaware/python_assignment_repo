# Unit 4 - Q3: File Methods and Exception Handling

file_name = "student.txt"

try:
    file = open(file_name, "r")

    print("File name:", file.name)
    print("File mode:", file.mode)

    print("\nUsing read():")
    print(file.read())

    # seek(0) moves the file pointer to the beginning.
    file.seek(0)
    print("\nUsing readline():")
    print(file.readline())

    file.seek(0)
    print("\nUsing readlines():")
    print(file.readlines())

    # tell() gives the current file position.
    print("Current file position:", file.tell())

    # Move to position 0 and show the position again.
    file.seek(0)
    print("Position after seek(0):", file.tell())

except FileNotFoundError:
    print("File not found. Run Q2 first to create student.txt.")
except PermissionError:
    print("Permission denied. Check file permissions.")
else:
    print("File operations completed successfully.")
finally:
    # Check whether file was opened before closing it.
    try:
        file.close()
        print("File closed.")
    except NameError:
        print("No file was opened.")

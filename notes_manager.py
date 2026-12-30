# Notes Management System

file_name = "notes.txt"

print("Welcome to Notes Management System")


# Writing notes into the file
try:
    file = open(file_name, "w", encoding="utf-8")

    file.write("Learn Python\n")
    file.write("Practice Java\n")
    file.write("Study programming\n")

    file.close()

    print("Notes saved successfully.")

except IOError:
    print("Error while writing to file.")


# Reading notes line by line
try:
    file = open(file_name, "r", encoding="utf-8")

    print("\n--- My Notes ---")

    line_number = 1

    while True:
        line = file.readline()

        # Check whether the end of file is reached
        if not line:
            break

        # Display numbered notes
        print(f"{line_number}. {line.strip()}")

        line_number += 1

    file.close()

except FileNotFoundError:
    print("Notes file not found.")

except IOError:
    print("Error while reading file.")

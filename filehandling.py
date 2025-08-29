# ---------------------------
# File Read & Write Challenge
# ---------------------------

in_file = open("input.txt", "r")
content = in_file.read()
in_file.close()

modified_content = content.upper()

out_file = open("output.txt", "w")
out_file.write(modified_content)
out_file.close()

print("File has been read and modified version saved to output.txt")


# ---------------------------
# Error Handling Lab
# ---------------------------

filename = input("Enter the filename: ")

try:
    f = open(filename, "r")
    content = f.read()
    f.close()
    print("File content:")
    print(content)

except FileNotFoundError:
    print("Error: The file does not exist.")

except IOError:
    print("Error: The file could not be read.")

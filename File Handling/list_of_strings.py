file = open("example.txt", "a")
strings = ["This is the first string.", "This is the second string.", "This is the third string."]
for string in strings:
    file.write(string + "\n")
file.close()

print("Strings have been appended to example.txt.")
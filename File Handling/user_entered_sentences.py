file = open("example.txt", "w")
for i in range(5):
    sentence = input("Enter sentence {}: ".format(i + 1))
    file.write(sentence + "\n")
file.close()

print("Sentences have been written to example.txt.")
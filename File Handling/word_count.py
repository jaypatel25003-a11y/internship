file = open("example.txt", "r")
content = file.read()
words = content.split()
word_count = {}
for word in words:
    word_count[word] = word_count.get(word, 0) + 1
for word, count in word_count.items():
    print(word + ":" + str(count))
file.close()
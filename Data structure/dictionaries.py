#Create a dictionary storing student names and marks.
student_marks={
    "Jay":92,
    "Heli":94,
    "Bob":93,
    "Rahi":92
}
print("Student marks dictionary:",student_marks)

#Add a new key-value pair to an existing dictionary.
student_marks["Eve"]=86
print("Update Student marks dictionary:",student_marks)

#Delete a key-value pair from a dictionary.
del student_marks["Bob"]
print("Delete Student marks dictionary :",student_marks)

#Merge two dictionaries into one.
additional_mark={
    "Jay":98,
    "Heli":96
}
print("Additional student dictionaries:",additional_mark)
student_marks.update(additional_mark)
print("Merge two dictionaries into one are:",student_marks)

#Check if a key exists in a dictionary.
if"Rahi" in student_marks:
    print("Rahi marks are:",student_marks)
    
#Count word frequency in a given string using a dictionary.
text="This is a sample text. This text contains some repeated words."
word_freq={}
for word in text.split():
    word_freq[word]=word_freq.get(word,0)+1
print("Word frequency dictionary:",word_freq)

#Find the key with the maximum value in a dictionary.
max_key=max(student_marks,key=student_marks.get)
print("Student with maximum marks is:",max_key,"-",student_marks[max_key])

#Reverse keys and values in a dictionary.
reversed_dict = {h:i for i, h in student_marks.items()}
print("Reversed Dictionary:", reversed_dict)

#Update the value for a specific key.
student_marks["Eve"] = 95
print("After Updating Eve Marks:", student_marks)

#Convert a list of tuples into a dictionary.
tuple_list = [( "Bob",93), ("Rahi",92), ("Jay",92)]
converted_dict = dict(tuple_list)
print("Converted Dictionary:", converted_dict)

original_file = open("example.txt", "r")
backup_file = open("example_backup.txt", "w")

for line in original_file:
    backup_file.write(line)

original_file.close()
backup_file.close()

print("Backup of example.txt has been created as example_backup.txt.")
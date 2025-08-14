with open("F1.txt", "r") as file1:
    content1 = file1.read()
with open("F2.txt", "r") as file2:
    content2 = file2.read()
with open("F3.txt", "w") as merged_file:
    merged_file.write(content1 + "\n" + content2)
print("Files merged successfully in F3")

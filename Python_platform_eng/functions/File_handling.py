with open("file.txt", "w") as f:
    f.write("Hello, World!\n")
    f.write("\nThis is a test file.")
    f.write("\nIt contains multiple lines of text.")

with open("file.txt", "r") as f:
    content = f.read()
    print(content)

import sys
if len(sys.argv) < 2:
    print("Usage: python script.py <filename>")
    sys.exit()
filename = sys.argv[1]
try:
    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()
        print(f"Contents of {filename}:\n")
        print(content)
except FileNotFoundError:
    print(f"Error: File '{filename}' not found.")

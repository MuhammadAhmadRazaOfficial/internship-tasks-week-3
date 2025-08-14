with open("F3.txt", "r") as merged_file:
    data = merged_file.read()
lines = data.split("\n")                
words = data.split()                    
characters = len(data)                
print(f"Lines: {len(lines)}")
print(f"Words: {len(words)}")
print(f"Characters: {characters}")

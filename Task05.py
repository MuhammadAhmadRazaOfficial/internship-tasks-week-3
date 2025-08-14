import os
def list_py_files():
    current_dir = os.getcwd()
    print(f"Python files in: {current_dir}\n")
    print(f"{'File Name':<30} {'Size (bytes)':>15}")
    print("-" * 45)
    for file in os.listdir(current_dir):
        if file.endswith(".py"):
            size = os.path.getsize(file)
            print(f"{file:<30} {size:>15}")
list_py_files()

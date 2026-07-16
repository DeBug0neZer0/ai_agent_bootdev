from functions.run_python_file import run_python_file

def main():
    print("--- Test 1: main.py usage ---")
    print(run_python_file("calculator", "main.py"))
    print("-" * 40)
    
    print("--- Test 2: main.py computation ---")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print("-" * 40)
    
    print("--- Test 3: tests.py validation execution ---")
    print(run_python_file("calculator", "tests.py"))
    print("-" * 40)
    
    print("--- Test 4: Traversal Sandboxing Breach Attempt ---")
    print(run_python_file("calculator", "../main.py"))
    print("-" * 40)
    
    print("--- Test 5: Missing Target Attempt ---")
    print(run_python_file("calculator", "nonexistent.py"))
    print("-" * 40)
    
    print("--- Test 6: Invalid Mime-Type Extension ---")
    print(run_python_file("calculator", "lorem.txt"))

if __name__ == "__main__":
    main()
from functions.write_file import write_file

def main():
    # Test case 1: Normal file overwrite
    print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))
    
    # Test case 2: Nested file creation requiring directory structure generation
    print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))
    
    # Test case 3: Sandboxing directory violation attempt
    print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))

if __name__ == "__main__":
    main()
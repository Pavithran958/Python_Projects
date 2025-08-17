# File Reader and Writer
# Developed by Pavithran

def write_file(filename, text):
    with open(filename, "w") as file:
        file.write(text)
    print("File written successfully!")

def read_file(filename):
    try:
        with open(filename, "r") as file:
            content = file.read()
            words = len(content.split())
        print("\n===== File Content =====")
        print(content)
        print(f"\nWord Count: {words}")
    except FileNotFoundError:
        print("File not found!")

def main():
    filename = "sample.txt"
    text = input("Enter some text to save in file: ")
    write_file(filename, text)
    read_file(filename)

if __name__ == "__main__":
    main()

try:
    with open("data.txt", "r") as file:
        print(file.read())


except FileNotFoundError:
    print("File not found.")
finally:
    print("End of program.")
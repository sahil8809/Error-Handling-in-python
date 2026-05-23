def division():
    while True:
     try:

        a = int(input("Enter any number :"))
        result = a%2==0
        if result == True:
            print("Even number")
        else:
            print("odd number")
     except Exception as wrong:    # here wrong is like a variable that holds what's the exactly error
        print("Error :",wrong)

     finally:
        print(80*"-")

division()



# def division ():
#     a = int(input("Enter a number :"))
#     result = a%2==0
#     if result is True:
#         print("even number")

#     else:
#         print("odd number")
# division()
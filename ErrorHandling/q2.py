

def odd_even():
    odd = []
    even = []

    while True:
        try:
            a = int(input("Enter any number (0 to exit): "))

            if a == 0:
                break

            elif a % 2 == 0:
                even.append(a)
            else:
                odd.append(a)

            # print("ODD :", odd)
            # print("EVEN :", even)

        except Exception as wrong:
            print("Error :", wrong)

        finally:
            print("Iteration done...\n")

    print("Final ODD :", odd)
    print("Final EVEN :", even)
    print("PROGRAM ENDED...!")

odd_even()
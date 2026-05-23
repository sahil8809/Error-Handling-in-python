def login():
    real_user = "sahil"
    real_password =12345

    while True:
        try:
            user = input("Enter username :")
            password = int(input("Enter password :"))

            if user!=real_user and password!=real_password:
                raise ValueError ("Both username and password are wrong...!")
            elif user!=real_user:
                raise ValueError("Wrong username!")
            elif password!=real_password:
                raise ValueError ("Wrong password!")
            
            print("login successfull")
            break
        except Exception as e:
            print("ERROR :",e)
login()
class ChatBook:
    def __init__(self):
        self.username=""
        self.password=""

    def book(self):
        userinput=input("""
                1. Press 1 for signup
                2. Press 2 for Signin
                3. Press 3 for post your content
                4. Press 4 for sending message
                """)
        
        if userinput=="1":
            self.signup()
        elif userinput=="2":
            pass
        elif userinput=="3":
            pass
        elif userinput=="4":
            pass

    def signup(self):
        self.username=input("Enter your Username or emailid Here : ")
        self.password=input("Enter your password Here : ")

        print("you have logged in Succesfully..")

        print("\n")



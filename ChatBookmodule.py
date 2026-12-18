class ChatBook:
    def __init__(self):
        self.username=""
        self.password=""
        self.loggedin=False
        self.book()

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
            self.signin()
        elif userinput=="3":
            self.post()
        elif userinput=="4":
            self.message()

    def signup(self):
        self.username=input("Enter your Username or emailid Here : ")
        self.password=input("Enter your password Here : ")

        print("signup Succesfull..")

        print("\n")
        self.book()

    def signin(self):
        if self.username=="" and self.password=="":
            print("Kindly first signup..")
        else:
            urn=input("Enter your username : ")
            pwd=input("Enter your password : ")

            if self.username==urn and self.password==pwd:
                print("you have signin succesfully")
                self.loggedin=True
            else:
                print("wrong password or username try again.")
                self.signin()

        print("\n")
        self.book()
        
    def post(self):

        if self.loggedin==False:
            print("kindly signin first.")
        else:
            content=input("write your post here : ")

            if content=="":
                print("empty text is not allowed , please write text here.")
                self.post()
            else:
                print("you have succesfully uploded you post")

        print("\n")
        self.book()

    def message(self):
        if self.loggedin==False:
            print("kindly signin first.")
        else:
            frd=input("friend name : ")
            message=input(f"write message here for {frd} : ")

            print("you have succesfully send this message")

        print("\n")
        self.book()


c1=ChatBook()







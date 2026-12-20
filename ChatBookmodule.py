class ChatBook:
    memory=[]

    def __init__(self):
        self.username=""
        self.__password=""
        self.loggedin=False
        self.book()
        

    def book(self):
        userinput=input("""
                1. Press 1 for signup
                2. Press 2 for Signin
                3. Press 3 for post your content
                4. Press 4 for sending message
                5. press 5 for logout
                6. press 6 to show all your accounts
                """)
        
        if userinput=="1":
            self.signup()
        elif userinput=="2":
            self.signin()
        elif userinput=="3":
            self.post()
        elif userinput=="4":
            self.message()
        elif userinput=="5":
            self.logout()
        elif userinput=="6":
            self.show_all_account()

    def signup(self):
        self.username=input("Enter your Username or emailid Here : ")
        self.__password=input("Enter your password Here : ")

        store=[]
        store.append(self.username)
        store.append(self.__password)

        ChatBook.memory.append(store)
        

        print("signup Succesfull..")

        print("\n")
        self.book()

    def signin(self):

        if self.username=="" and self.__password=="":
            print("Kindly first signup..")
        else:
            urn=input("Enter your username : ")
            pwd=input("Enter your password : ")



            if self.username==urn and self.__password==pwd:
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

    def logout(self):

        logout_account=ChatBook.memory.pop()

        print(f"successfully loggedout from account {logout_account[0]}")

    def show_all_account(self):
        for i in ChatBook.memory:
            print(f"account {i[0]} & password {i[1]}")


c1=ChatBook()









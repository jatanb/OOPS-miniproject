class animal:
    def __init__(self):
        self.bark="bark"
    def speak(sekf):
        print("jatan is billionaire")


class second(animal):
    def __init__(self):
        super().__init__()
        self.wo="wo"
    def speak(self):
        super().speak()
        self.laugh="laugh"

# ani1=second()
# print(ani1.bark)
# print(ani1.wo)
# print(ani1.speak())

#hairachihcal inheritance

class college:
    def __init__(self):
        self.name="jatan"

class classr(college):
    def marks(self):
        super().__init__()
        self.mark="99"

class bench(classr):
    def __init__(self):
        super().marks()
        self.id="88"
        
        print(f"name of student is {self.name} , mark is {self.marks} and id is {self.id}")

c1=bench()

print(c1.id)
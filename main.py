class breed:
    type="dog"
    def __init__(self, age, name, colour):
        self.a=age
        self.n=name
        self.c=colour

dog1=breed(10,"cat","orange")
print(dog1.a)
print(dog1.c)
print(dog1.n)
print(dog1.type)
dog2=breed(2,"tiger of the woods","sand")
print(dog2.a)
print(dog2.c)
print(dog2.n)
print(dog2.type)
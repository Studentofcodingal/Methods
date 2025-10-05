class Cat:

    # instance attributes
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # instance method
    def sing(self, song):
        return "{} sings {}".format(self.name, song)
    
    def dance(self):
        return "{} is now dancing".format(self.name)
    
# instance the object
Fluff = Cat("Fluff", 10)

# call our instance methods
print(Fluff.sing(" 'Happy' "))
print(Fluff.dance())
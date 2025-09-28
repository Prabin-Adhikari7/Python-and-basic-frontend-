class Animal():
    def __init__ (self, name, animaltype):
        self.name = name
        self.type = animaltype
    
animal1= Animal("dog", "mammal")
print(animal1.name) 
print(animal1.type)
# this is how we create a class and object of that class
# we use __init__ function to initialize the class with attributes      

class Dog(Animal):
    def __init__ (self, name, animaltype, breed):
        super().__init__(name, animaltype)
        self.breed = breed  

dog1= Dog("dog", "mammal", "German Shepherd")
print(dog1.name)    
#  this is how we create a subclass and object of that subclass
# we use super() function to inherit the attributes of the parent class
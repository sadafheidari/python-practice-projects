# create a main class with 2 subclasses for it

class Animal:
    def __init__(self,name,age,weight,kind,color):
        self.name = name
        self.age = age
        self.weight = weight
        self.kind = kind
        self.color = color

    def eat(self, food):
        print(f'{self.name} eates {food} every day.')

    def drink(self, liquid):
        print(f'{self.name} drinks {liquid} every day.')

class lion(Animal):
    def hunt(self, bird):
        print(f'{self.name} hunts {bird} every day.')

class cat(Animal):
    pass

lion1= lion("max",3, 40,"African", "yellow")
cat1= cat("May",4,8,"ragdoll","with")

print(lion1.name)
print(lion1.kind)
lion1.eat("meat")
lion1.drink("water")
lion1.hunt("bird")

print(cat1.color)
print(cat1.name)
cat1.drink("milk")
cat1.eat("fish")


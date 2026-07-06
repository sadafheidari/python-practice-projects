# build a class for person object , with name as attribute and talk as a method


class Human:

    def __init__(self,name):
        self.name = name

    def talk(self, weather):
        print(f'{self.name} is talking about the {weather}')


person1= Human("Sadaf")
print(person1.name)
person1.talk(" cold weather")

person2=Human("Arman")
print(person2.name)
person2.talk(" hot weather")

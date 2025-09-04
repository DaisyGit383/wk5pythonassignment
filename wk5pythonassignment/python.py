#Activity 1
# Parent-Main class
class Flower:
    def __init__(self, name, color, fragrance):
        self._name = name # Encapsulation (protected attribute)
        self._color = color
        self._fragrance = fragrance

    def describe(self):
        print(f"{self._name} is a {self._color} flower with a {self._fragrance} fragrance.")

# Subclass 0ne;i used a rose flower as my first flower 
class Rose(Flower): # Inheritance from Flower
    def __init__(self, color, fragrance, thorns=True):
        super().__init__("Rose", color, fragrance)
        self.thorns = thorns

    def special_feature(self): # Polymorphism
        if self.thorns:
            print("This rose symbolizes love but can still prick with its thorns ")
        else:
            print("This rose is rare and grows without thorns ")

# Subclass 2;i used sunflower as my second flower
class Sunflower(Flower): # Inheritance from Flower
    def __init__(self, color="Yellow", fragrance="mild"):
        super().__init__("Sunflower", color, fragrance)

    def special_feature(self): # Polymorphism
        print("The  growing sunflower turns towards the sunlight.")

# ..
rose = Rose("Red", "sweet")
sunflower = Sunflower()

rose.describe()
rose.special_feature()

sunflower.describe()
sunflower.special_feature()

#Activity 2
class Animal:
    def move(self):
        print("Animals moves in different ways.")

class Dog(Animal):
    def move(self):
        print("Dog runs on four legs ")

class Bird(Animal):
    def move(self):
        print("Bird flies in the sky ")

class Fish(Animal):
    def move(self):
        print("Fish swims in water ")

class Snake(Animal):
    def move(self):
        print("Snake slithers on the ground ")

# ..
animals = [Dog(), Bird(), Fish(), Snake()]

for a in animals:
    a.move()


from abc import ABC, abstractmethod
import random

class Pet(ABC):
    def __init__(self, name, species):
        self.name = name
        self.species = species
        self.hunger = 50
        self.happiness = 50

    @abstractmethod
    def make_sound(self):
        pass

    def play(self):
        self.happiness = min(100, self.happiness + 20)
        self.hunger = min(100, self.hunger + 5)
        print(f"{self.name} enjoys playing! Happiness: {self.happiness}, Hunger: {self.hunger}")

    def feed(self):
        self.hunger = max(0, self.hunger - 30)
        self.happiness = min(100, self.happiness + 10)
        print(f"{self.name} is fed! Happiness: {self.happiness}, Hunger: {self.hunger}")

    def status(self):
        print(f"Name: {self.name}, Species: {self.species}, Happiness: {self.happiness}, Hunger: {self.hunger}")

class Dog(Pet):
    def __init__(self, name, breed):
        super().__init__(name, "Dog")
        self.breed = breed

    def make_sound(self):
        return "Woof!"

    def fetch(self):
        print(f"{self.name} fetches the ball!")
        self.play()

class Cat(Pet):
    def __init__(self, name, color):
        super().__init__(name, "Cat")
        self.color = color

    def make_sound(self):
        return "Meow!"

    def sleep(self):
        print(f"{self.name} is sleeping soundly.")
        self.happiness = min(100, self.happiness + 15)
        self.hunger = min(100, self.hunger + 2)

class Parrot(Pet):
    def __init__(self, name, can_talk):
        super().__init__(name, "Parrot")
        self.can_talk = can_talk

    def make_sound(self):
        if self.can_talk:
            phrases = ["Hello!", "Pretty bird!", "Want a cracker?"]
            return random.choice(phrases)
        else:
            return "Squawk!"

    def teach_phrase(self, phrase):
        if self.can_talk:
            print(f"{self.name} learned to say: {phrase}")
        else:
            print(f"{self.name} cannot learn to talk.")

# Example Usage
dog = Dog("Buddy", "Golden Retriever")
cat = Cat("Whiskers", "Gray")
parrot = Parrot("Polly", True)

pets = [dog, cat, parrot]

for pet in pets:
    pet.status()
    print(f"{pet.name} says: {pet.make_sound()}")
    pet.feed()
    pet.play()

dog.fetch()
cat.sleep()
parrot.teach_phrase("Good morning!")
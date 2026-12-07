# inhabitant.py
# Parent class: holds everything Human and Robot have in common


class Inhabitant:
    # class attribute: the most energy any inhabitant can have
    MAX_ENERGY = 100

    def __init__(self, name="Inhabitant", age=0, energy=MAX_ENERGY):
        # instance attributes shared by every inhabitant
        self.name = name
        self.age = age
        self.energy = energy

    # get one year older
    def grow(self):
        self.age = self.age + 1

    # gain energy, but never more than the maximum
    def eat(self, amount):
        self.energy = self.energy + amount
        if self.energy > self.MAX_ENERGY:
            self.energy = self.MAX_ENERGY

    # use up energy, but never drop below zero
    def move(self, distance):
        self.energy = self.energy - distance
        if self.energy < 0:
            self.energy = 0

    # formal string representation, for programmers
    def __repr__(self):
        return f"Inhabitant(name={self.name}, age={self.age}, energy={self.energy})"

    # informal string representation, for people
    def __str__(self):
        return f"Inhabitant {self.name} is {self.age} years old."
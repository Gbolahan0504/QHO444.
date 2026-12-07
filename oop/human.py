# A class describing a human


class Human:
    # class attribute: a constant shared by every human
    MAX_ENERGY = 100

    def __init__(self):
        # instance attributes: each human gets its own copy
        self.name = "Human"
        self.age = 0
        self.energy = Human.MAX_ENERGY    # start with full energy

    def display(self):
        # Show the human's name
        print(f"I am {self.name}")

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
        return f"Human(name={self.name}, age={self.age}, energy={self.energy})"

    # informal string representation, for people
    def __str__(self):
        return f"Human {self.name} is {self.age} years old."


# Only runs when this file is executed directly
if __name__ == "__main__":
    human = Human()
    print(repr(human))
    human.move(30)      # energy 100 -> 70
    print(repr(human))
    human.eat(50)       # 70 + 50 = 120, capped at 100
    print(repr(human))
    human.move(500)     # 100 - 500 = -400, stopped at 0
    human.grow()        # age 0 -> 1
    print(repr(human))
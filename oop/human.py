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

    # formal string representation, for programmers
    def __repr__(self):
        return f"Human(name={self.name}, age={self.age}, energy={self.energy})"

    # informal string representation, for people
    def __str__(self):
        return f"Human {self.name} is {self.age} years old."


# Only runs when this file is executed directly
if __name__ == "__main__":
    human = Human()
    human.display()
    print(repr(human))
    print(human)
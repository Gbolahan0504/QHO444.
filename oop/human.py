# human.py
# A human is a type of inhabitant

from inhabitant import Inhabitant


class Human(Inhabitant):
    def __init__(self, name="Human", age=0, energy=Inhabitant.MAX_ENERGY):
        # hand the values to the parent class to set up name, age and energy
        super().__init__(name, age, energy)

    # show the human's name
    def display(self):
        print(f"I am {self.name}")

    # formal string representation, for programmers
    def __repr__(self):
        return f"Human(name={self.name}, age={self.age}, energy={self.energy})"

    # informal string representation, for people
    def __str__(self):
        return f"Human {self.name} is {self.age} years old."


# Only runs when this file is executed directly
if __name__ == "__main__":
    # create an object of type Human
    human = Human()

    # display the current state of the object
    print(repr(human))

    # these methods now come from Inhabitant
    human.move(10)
    human.grow()
    print(repr(human))
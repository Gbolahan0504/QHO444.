# robot.py
# A class describing a robot


class Robot:
    # class attributes: shared by every robot
    laws = "Protect, Obey and Survive"
    MAX_ENERGY = 100

    # static method: belongs to the class, needs no object
    @staticmethod
    def the_laws():
        print(Robot.laws)

    # class method: receives the class (cls) and uses it to build a new robot
    @classmethod
    def assemble(cls):
        return cls("Assembled Robot")

    # initialiser: sets up each new robot
    def __init__(self, name="Robot"):
        # instance attributes: each robot gets its own copy
        self.name = name
        self.age = 0
        self.energy = 0    # robots start with no energy

    # instance method: works on one robot object
    def display(self):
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
        return f"Robot(name={self.name}, age={self.age}, energy={self.energy})"

    # informal string representation, for people
    def __str__(self):
        return f"Robot {self.name} is {self.age} years old."


# Only runs when this file is executed directly
if __name__ == "__main__":
    robot = Robot()
    print(repr(robot))
    robot.eat(150)      # 0 + 150 = 150, capped at 100
    print(repr(robot))
    robot.move(40)      # energy 100 -> 60
    print(repr(robot))
    robot.move(100)     # 60 - 100 = -40, stopped at 0
    robot.grow()        # age 0 -> 1
    print(repr(robot))
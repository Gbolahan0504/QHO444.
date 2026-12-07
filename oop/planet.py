# planet.py
# A class describing a planet that holds humans and robots

from human import Human
from robot import Robot


class Planet:
    def __init__(self, name="Planet"):
        # instance attributes: each planet has its own name and lists
        self.name = name
        self.humans = []    # starts with no humans
        self.robots = []    # starts with no robots

    # add a human object to the list of humans
    def add_human(self, human):
        self.humans.append(human)

    # remove a human object from the list of humans
    def remove_human(self, human):
        self.humans.remove(human)

    # add a robot object to the list of robots
    def add_robot(self, robot):
        self.robots.append(robot)

    # remove a robot object from the list of robots
    def remove_robot(self, robot):
        self.robots.remove(robot)

    # formal string representation, for programmers
    def __repr__(self):
        return f"Planet(name={self.name}, humans={self.humans}, robots={self.robots})"

    # informal string representation, for people
    def __str__(self):
        return f"Planet {self.name} has {len(self.humans)} humans and {len(self.robots)} robots."


# Only runs when this file is executed directly
if __name__ == "__main__":
    earth = Planet("Earth")
    print(earth)

    # create some inhabitants
    human = Human()
    robot1 = Robot("R1")
    robot2 = Robot("R2")

    # add them to the planet
    earth.add_human(human)
    earth.add_robot(robot1)
    earth.add_robot(robot2)
    print(earth)
    print(repr(earth))

    # remove one robot
    earth.remove_robot(robot1)
    print(earth)
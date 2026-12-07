# A class describing a universe made up of planets

import random

from planet import Planet
from human import Human
from robot import Robot


class Universe:
    def __init__(self):
        # instance attribute: the universe starts with no planets
        self.planets = []

    # create a planet, fill it with random inhabitants, and add it to the universe
    def generate(self):
        # name each planet by its position, e.g. "Planet 1"
        planet = Planet(f"Planet {len(self.planets) + 1}")

        # add between 1 and 10 humans
        for count in range(random.randint(1, 10)):
            planet.add_human(Human())

        # add between 1 and 10 robots
        for count in range(random.randint(1, 10)):
            planet.add_robot(Robot())

        self.planets.append(planet)


# Only runs when this file is executed directly
if __name__ == "__main__":
    universe = Universe()

    # build three planets
    for count in range(3):
        universe.generate()

    # show each planet
    for planet in universe.planets:
        print(planet)
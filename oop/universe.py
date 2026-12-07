# A class describing a universe made up of planets

import random

import matplotlib.pyplot as plt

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

    # draw a bar chart of each planet's population
    def show_populations(self, selection):
        names = []
        counts = []

        # collect one name and one number for each planet
        for planet in self.planets:
            humans = len(planet.inhabitants['humans'])
            robots = len(planet.inhabitants['robots'])

            names.append(planet.name)

            # choose which number to plot
            if selection == "human":
                counts.append(humans)
            elif selection == "robot":
                counts.append(robots)
            else:
                counts.append(humans + robots)

        # pick a title to match the selection
        if selection == "human":
            title = "Humans on each planet"
        elif selection == "robot":
            title = "Robots on each planet"
        else:
            title = "Total population of each planet"

        # draw the chart
        plt.bar(names, counts)
        plt.title(title)
        plt.xlabel("Planet")
        plt.ylabel("Population")
        plt.show()


# Only runs when this file is executed directly
if __name__ == "__main__":
    universe = Universe()

    # build three planets
    for count in range(3):
        universe.generate()

    # show each planet in text
    for planet in universe.planets:
        print(planet)

    # show one chart for each option
    universe.show_populations("human")
    universe.show_populations("robot")
    universe.show_populations("all")
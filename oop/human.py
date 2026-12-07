# A class describing a human


class Human:
    # class attribute: a constant shared by every human
    MAX_ENERGY = 100

    def __init__(self):
        # instance attributes: each human gets its own copy
        self.name = "Human"
        self.age = 0
        self.energy = Human.MAX_ENERGY    # TODO: set this to the class constant

    def display(self):
        # show the human's name
        print(f"I am {self.name}")

# Only runs when this file is executed directly
if __name__ == "__main__":
    human = Human()
    human.display()
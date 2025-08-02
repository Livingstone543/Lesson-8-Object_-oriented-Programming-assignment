class Robot:
    def __init__(self, name, model, purpose):
        self.name = name
        self.model = model
        self.purpose = purpose

    def introduce(self):
        print(f" Hello! I am {self.name}.")
        print(f" Model: {self.model}")
        print(f" I am designed to: {self.purpose}")

my_robot = Robot("RoboX", "RX-2025", "Assist students in learning and solving problems")

my_robot.introduce()
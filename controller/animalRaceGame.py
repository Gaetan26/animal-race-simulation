#Import all the files, be careful here there will be a lot of errors
from models.animalClass import Monkey
from models.animalClass import Dog
from models.animalClass import TurtleRacer
from models.animalClass import Fox
from models.foodClass import Lettuce
from models.foodClass import Banana
from models.foodClass import Bone
from models.foodClass import Chick
from models.raceTrackClass import RaceTrack
import random


class AnimalRaceGame:
    def __init__(self):
        self.track = RaceTrack(1000, 300, 4)  # 4 lanes: monkey, dog, turtle, fox
        self.finish_line = 450

    def create_animals(self):
        # Each animal starts in the center of its own lane.
        lanes = self.track.lane_ys
        monkey = Monkey((-450, lanes[0]))
        dog = Dog((-450, lanes[1]))
        turtle_racer = TurtleRacer((-450, lanes[2]))
        fox = Fox((-450, lanes[3]))

        return monkey, dog, turtle_racer, fox

    def create_food_items(self, num_items):
        starting_line = -(self.track.width // 2) + 50
        finish_line = (self.track.width // 2) - 50
        food_classes = [Bone, Lettuce, Banana, Chick]
        lanes = self.track.lane_ys

        def random_position():
            return (random.randint(starting_line, finish_line), random.choice(lanes))

        # One food of each type is guaranteed, the rest is random.
        foods = [food_class(random_position()) for food_class in food_classes]
        extra = max(0, num_items - len(food_classes))
        foods += [random.choice(food_classes)(random_position()) for _ in range(extra)]

        return foods
import turtle
import random

# Terrain colors (one favorite zone per animal)
FOREST = "light green"   # monkey
WATER = "light blue"     # turtle
FOX_ZONE = "light coral" # fox
DOG_ZONE = "burlywood"   # dog (dirt path)

# The Animal class represents a generic animal in the race.
# It includes basic attributes and methods that all animals will share.
class Animal:
    def __init__(self, shape, color, start_pos):
        # Initialize a turtle object to represent the animal on the screen.
        self.turtle = turtle.Turtle()
        self.turtle.shape(shape)  # Set the shape of the turtle to represent the animal.
        self.turtle.color(color)  # Set the color of the turtle.
        self.turtle.penup()  # Lift the pen so the turtle does not draw on the screen.
        self.turtle.goto(start_pos)  # Move the turtle to the starting position.
        self.speed = 1  # Initialize the speed of the animal.
        self.last_color = "white"  # Track the last terrain color the animal was on.

    # Method to move the animal forward based on its speed.
    def move(self, track):
        self.turtle.forward(self.speed)
        self.check_area(track)  # Check the terrain under the animal and adjust speed if needed.

    # Method to get the current position of the animal.
    def get_position(self):
        return self.turtle.xcor(), self.turtle.ycor()

    # Method to double the speed of the animal, used when the animal finds food.
    def double_speed(self):
        self.speed *= 2

    # Method to check the terrain color under the animal and adjust speed accordingly.
    def check_area(self, track):
        current_x = self.turtle.xcor()  # Get the current x-coordinate of the turtle.
        current_color = track.get_color_under_turtle(current_x)  # Get the color of the track under the turtle.
        if current_color != self.last_color:  # If the terrain color has changed,
            self.adjust_speed(current_color)  # Adjust the speed based on the new terrain color.
            self.last_color = current_color  # Update the last color to the new terrain color.

    # Placeholder method to adjust speed based on the terrain color.
    def adjust_speed(self, color):
        pass

# The Dog class represents a dog in the race.
# It is faster on its own zone (burlywood) and slower on the other animals' zones.
class Dog(Animal):
    def __init__(self, start_pos):
        super().__init__("images/dog.gif", "brown", start_pos)  # Initialize with a dog shape and brown color.

    def adjust_speed(self, color):
        if color == DOG_ZONE:
            self.speed += 0.5
        elif color in (FOREST, WATER, FOX_ZONE):
            self.speed -= 0.5
        else:  # Normal terrain.
            self.speed = 1

# The TurtleRacer class represents a turtle in the race.
class TurtleRacer(Animal):
    def __init__(self, start_pos):
        super().__init__("turtle", "green", start_pos)  # Initialize with a turtle shape and green color.

    def adjust_speed(self, color):
        if color == WATER:
            self.speed += 0.5
        elif color in (FOREST, FOX_ZONE, DOG_ZONE):
            self.speed -= 0.5
        else:  # Normal terrain.
            self.speed = 1

# The Monkey class represents a monkey in the race.
class Monkey(Animal):
    def __init__(self, start_pos):
        super().__init__("images/monkey.gif", "orange", start_pos)  # Initialize with a monkey shape and orange color.

    def adjust_speed(self, color):
        if color == FOREST:
            self.speed += 0.5
        elif color in (WATER, FOX_ZONE, DOG_ZONE):
            self.speed -= 0.5
        else:  # Normal terrain.
            self.speed = 1

# The Fox class represents a fox in the race.
class Fox(Animal):
    def __init__(self, start_pos):
        super().__init__("images/fox.gif", "light coral", start_pos)  # Initialize with a fox shape and light red color.

    def adjust_speed(self, color):
        if color == FOX_ZONE:
            self.speed += 0.5
        elif color in (FOREST, WATER, DOG_ZONE):
            self.speed -= 0.5
        else:  # Normal terrain.
            self.speed = 1
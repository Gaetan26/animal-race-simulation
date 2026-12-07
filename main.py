from controller.animalRaceGame import *
import turtle

def is_close(animal, food):
    """True if the animal is on the food (within 10 pixels on both axes)."""
    return (abs(animal.get_position()[0] - food.get_position()[0]) < 10
            and abs(animal.get_position()[1] - food.get_position()[1]) < 10)

def initialize():
    # Register shapes
    turtle.register_shape("images/dog.gif")
    turtle.register_shape("images/monkey.gif")
    turtle.register_shape("images/fox.gif")
    turtle.register_shape("images/banana.gif")
    turtle.register_shape("images/bone.gif")
    turtle.register_shape("images/lettuce.gif")
    turtle.register_shape("images/chick.gif")

    game = AnimalRaceGame()
    # light green = singe, light blue = tortue, light coral = renard, burlywood = chien
    game.track.create_random_areas(6, ["light green", "light blue", "light coral", "burlywood"])
    monkey, dog, turtle_racer, fox = game.create_animals()
    foods = game.create_food_items(6)

    game.track.draw_lanes()

    # Which animal eats which food
    eaters = [
        (monkey, Banana),
        (dog, Bone),
        (turtle_racer, Lettuce),
        (fox, Chick),
    ]
    racers = [monkey, dog, turtle_racer, fox]

    while all(racer.get_position()[0] < game.finish_line for racer in racers):
        for racer in racers:
            racer.move(game.track)

        print(monkey.speed, "   ", dog.speed, "   ", turtle_racer.speed, "   ", fox.speed)
        print(monkey.last_color, "   ", dog.last_color, "   ", turtle_racer.last_color, "   ", fox.last_color)

        for food in foods[:]:
            for animal, food_type in eaters:
                if isinstance(food, food_type) and is_close(animal, food):
                    animal.double_speed()
                    food.hide()
                    foods.remove(food)
                    break

    winners = []
    if monkey.get_position()[0] >= game.finish_line:
        winners.append("Monkey")
    if dog.get_position()[0] >= game.finish_line:
        winners.append("Dog")
    if turtle_racer.get_position()[0] >= game.finish_line:
        winners.append("Turtle")
    if fox.get_position()[0] >= game.finish_line:
        winners.append("Fox")

    if len(winners) > 1:
        display_text = "It's a tie between: " + ", ".join(winners)
    else:
        display_text = f"The winner is: {winners[0]}"

    # Display the winner in the window
    winner_turtle = turtle.Turtle()
    winner_turtle.penup()
    winner_turtle.hideturtle()
    winner_turtle.goto(0, 0)
    winner_turtle.write(display_text, align="center", font=("Arial", 24, "normal"))

    turtle.done()

if __name__ == "__main__":
    initialize()

from controller.animalRaceGame import *
import turtle

def initialize():       
    # Register shapes
    turtle.register_shape("images/dog.gif")
    turtle.register_shape("images/monkey.gif")
    turtle.register_shape("images/banana.gif")
    turtle.register_shape("images/bone.gif")
    turtle.register_shape("images/lettuce.gif")

    game = AnimalRaceGame()
    game.track.create_random_areas(5, ["light green", "light blue"])
    monkey, dog, turtle_racer = game.create_animals()
    foods = game.create_food_items(5)
    
    game.track.draw_lanes()

    while monkey.get_position()[0] < game.finish_line and dog.get_position()[0] < game.finish_line and turtle_racer.get_position()[0] < game.finish_line:
        monkey.move(game.track)
        dog.move(game.track)
        turtle_racer.move(game.track)
        print(monkey.speed,"   ",dog.speed,"   ",turtle_racer.speed)
        print(monkey.last_color,"   ",dog.last_color,"   ",turtle_racer.last_color)

        for food in foods:
            if isinstance(food, Banana) and abs(monkey.get_position()[0] - food.get_position()[0]) < 10 and abs(monkey.get_position()[1] - food.get_position()[1]) < 10:
                monkey.double_speed()
                food.hide()
                foods.remove(food)
                break

            if isinstance(food, Bone) and abs(dog.get_position()[0] - food.get_position()[0]) < 10 and abs(dog.get_position()[1] - food.get_position()[1]) < 10:
                dog.double_speed()
                food.hide()
                foods.remove(food)
                break

            if isinstance(food, Lettuce) and abs(turtle_racer.get_position()[0] - food.get_position()[0]) < 10 and abs(turtle_racer.get_position()[1] - food.get_position()[1]) < 10:
                turtle_racer.double_speed()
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

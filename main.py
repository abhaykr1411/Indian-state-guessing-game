import turtle
from ImageHelper import get_gif_size
import pandas

def get_mouse_click_coor(x, y):
    print(x, y)

def main():
    image = "IndiaMap.gif"
    img_height, img_width = get_gif_size(image)

    screen = turtle.Screen()
    if img_height and img_width:
        screen.setup(width=img_width, height=img_height)
        screen.title("Indian state game")
        screen.addshape(image)
        turtle.shape(image)
    else:
        print("could not setup screen")
        return

    turtle.onscreenclick(get_mouse_click_coor)

    data = pandas.read_csv("state.csv")
    all_state = data.state.tolist()
    guessed_state = []

    while(len(guessed_state) < 31):
        answer_state = screen.textinput(title="Guess the state?", prompt="What's another state name?").title()
        if answer_state in all_state:
            guessed_state.append(answer_state)
            text = turtle.Turtle()
            text.hideturtle()
            text.penup()
            state_sheet = data[data.state == answer_state]

            font_size = 14
            vertical_offset = font_size / 2
            new_y = state_sheet.y.item() - vertical_offset

            text.goto((state_sheet.x.item(), new_y))
            text.write(answer_state, font=("Arial", font_size, "bold"))
                
    turtle.mainloop()

if __name__ == "__main__":
    main()
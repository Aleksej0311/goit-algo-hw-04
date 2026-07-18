import turtle

def koch_segment(t, order, size):
    if order == 0:
        t.forward(size)
    else:
        size /= 3.0
        koch_segment(t, order-1, size)  # перша частина
        t.left(60)                      # поворот
        koch_segment(t, order-1, size)  # друга частина
        t.right(120)                    # поворот
        koch_segment(t, order-1, size)  # третя частина
        t.left(60)                      # поворот
        koch_segment(t, order-1, size)  # четверта частина

def koch_snowflake(t, order, size):
    for _ in range(3):
        koch_segment(t, order, size)
        t.right(120)

def main():
    window = turtle.Screen()
    window.bgcolor("white")
    
    t = turtle.Turtle()
    t.speed(0)
    t.color("blue")
    
    order = int(input("Enter the level of recursion (0-6): "))
    size = 300
    
    koch_snowflake(t, order, size)
    
    t.hideturtle()
    window.exitonclick()

if __name__ == "__main__":
    main()

import turtle, math, colorsys

screen = turtle.Screen()
screen.setup(width=1.0, height=1.0)  # Abre a janela em tela cheia
screen.bgcolor("black")
screen.colormode(1.0)
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.pensize(3)      # Linha um pouco mais grossa para combinar com o tamanho maior
N, S = 1400, 170  # Escala aumentada de 60 para 170

for i in range(N):
    a = i / N * 12 * math.pi
    r = (math.exp(math.cos(a))
         - 2 * math.cos(4 * a)
         - math.sin(a / 12) ** 5)
    x = S * r * math.sin(a)
    y = S * r * math.cos(a)

    t.color(colorsys.hsv_to_rgb(i / N, 1, 1))
    t.goto(x, y)
    if i % 7 == 0:
        t.goto(0, 0)
        t.goto(x, y)
        t.dot(7)  # Pontos maiores nas pontas

    if i % 20 == 0:
        screen.update()

turtle.done()

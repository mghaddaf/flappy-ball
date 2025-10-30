import pgzrun
WIDTH = 1000
HEIGHT = 600
TITLE = "flappy ball"
message = ""
acceleration_a = 2000
class Circle:
    def __init__(self, radius, x, y, vx, vy, color):
        self.radius = radius
        self.x = x
        self.y = y
        self.vx = vx
        self.vy = vy
        self.color = color
    def draw(self):
        screen.draw.filled_circle((self.x, self.y), self.radius, self.color)
sphere = Circle(50, 70, 70, 500, 0, "red")

def draw():
    screen.fill("Black")
    sphere.draw()

def update(dt):
    uy = sphere.vy
    sphere.vy = sphere.vy + acceleration_a * dt
    sphere.y = sphere.y + (uy + sphere.vy) / 2 * dt
    distance = sphere.vx * dt
    sphere.x = sphere.x + distance
    if sphere.y >= 550:
        sphere.vy = sphere.vy * -1
    if sphere.x <= 50 or sphere.x >= 950:
        sphere.vx = sphere.vx * -1


pgzrun.go()
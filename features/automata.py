import tkinter as tk
import random
import math

class WaterParticle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.vx = 0
        self.vy = 0
        self.density = 0
        self.pressure = 0

    def update(self, dt, width, height, grid, cell_size):
        self.vy += 0.5

        new_x = self.x + self.vx
        new_y = self.y + self.vy

        grid_x = int(new_x)
        grid_y = int(new_y)

        if 0 <= grid_x < width and 0 <= grid_y < height:
            if grid[grid_y][grid_x] is None:
                self.x = new_x
                self.y = new_y
            else:
                directions = [-1, 1, -2, 2, -3, 3]
                random.shuffle(directions)
                moved = False

                for dx in directions:
                    test_x = int(self.x + dx)
                    test_y = int(self.y)

                    if 0 <= test_x < width and 0 <= test_y < height:
                        if grid[test_y][test_x] is None:
                            self.x = test_x
                            self.y = test_y
                            self.vx = dx * 0.3
                            moved = True
                            break

                if not moved:
                    test_y = int(self.y - 1)
                    if 0 <= test_y < height and grid[test_y][grid_x] is None:
                        self.y = test_y
                        self.vy = -2
                    else:
                        self.vy *= 0.5
                        self.vx *= 0.8
        else:
            if new_x < 0 or new_x >= width:
                self.vx *= -0.3
            if new_y >= height:
                self.y = height - 1
                self.vy *= -0.2
            elif new_y < 0:
                self.y = 0
                self.vy = 0

        self.vx *= 0.99
        self.vy *= 0.99


class FluidAutomataTk:
    def __init__(self, width=60, height=40, cell_size=10):
        self.width = width
        self.height = height
        self.cell_size = cell_size

        self.particles = []
        self.grid = [[None for _ in range(width)] for _ in range(height)]

        self.root = tk.Tk()
        self.root.title("Automata")
        self.canvas = tk.Canvas(self.root,
                                width=self.width * self.cell_size,
                                height=self.height * self.cell_size,
                                bg="black")
        self.canvas.pack()

        control_frame = tk.Frame(self.root)
        control_frame.pack(pady=10)

        self.add_fluid_btn = tk.Button(control_frame, text="Agregar Agua", command=self.add_water)
        self.add_fluid_btn.pack(side=tk.LEFT, padx=5)

        self.clear_btn = tk.Button(control_frame, text="Limpiar", command=self.clear_all)
        self.clear_btn.pack(side=tk.LEFT, padx=5)

        self.obstacle_mode = False
        self.flow_active = False
        self.flow_x = 0

        self.canvas.bind("<Button-1>", self.on_click)
        self.canvas.bind("<B1-Motion>", self.on_drag)
        self.canvas.bind("<Button-3>", self.on_right_click)
        self.canvas.bind("<B3-Motion>", self.on_right_drag)

        self.frame_count = 0
        self.fps = 0
        self.last_time = self.root.tk.call('clock', 'milliseconds')

    def toggle_obstacle_mode(self):
        self.obstacle_mode = not self.obstacle_mode

    def on_click(self, event):
        x = event.x // self.cell_size
        y = event.y // self.cell_size

        if self.obstacle_mode:
            self.add_obstacle(x, y)
        else:
            self.flow_active = True
            self.flow_x = x
            self.add_water_at(x, y, 20)

    def on_drag(self, event):
        x = event.x // self.cell_size
        y = event.y // self.cell_size

        if self.obstacle_mode:
            self.add_obstacle(x, y)
        elif self.flow_active:
            self.flow_x = x
            self.add_water_at(x, y, 5)

    def on_right_click(self, event):
        x = event.x // self.cell_size
        y = event.y // self.cell_size
        self.remove_obstacle(x, y)

    def on_right_drag(self, event):
        x = event.x // self.cell_size
        y = event.y // self.cell_size
        self.remove_obstacle(x, y)

    def add_obstacle(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.grid[y][x] = "obstacle"

    def remove_obstacle(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            self.grid[y][x] = None

    def add_water(self):
        x = random.randint(5, self.width - 5)
        self.add_water_at(x, 5, 30)

    def add_water_at(self, x, y, count):
        for _ in range(count):
            px = x + random.uniform(-1, 1)
            py = y + random.uniform(-0.5, 0.5)
            particle = WaterParticle(px, py)
            self.particles.append(particle)

    def clear_all(self):
        self.particles = []
        self.grid = [[None for _ in range(self.width)] for _ in range(self.height)]

    def update_grid(self):
        for y in range(self.height):
            for x in range(self.width):
                if self.grid[y][x] == "obstacle":
                    continue
                self.grid[y][x] = None

        for particle in self.particles:
            grid_x = int(particle.x)
            grid_y = int(particle.y)
            if 0 <= grid_x < self.width and 0 <= grid_y < self.height:
                self.grid[grid_y][grid_x] = particle

    def step(self):
        self.update_grid()

        for particle in self.particles:
            particle.update(1.0, self.width, self.height, self.grid, self.cell_size)

        if self.flow_active:
            self.add_water_at(self.flow_x, 2, 3)

    def draw(self):
        self.canvas.delete("all")

        for y in range(self.height):
            for x in range(self.width):
                if self.grid[y][x] == "obstacle":
                    self.canvas.create_rectangle(
                        x * self.cell_size, y * self.cell_size,
                        (x + 1) * self.cell_size, (y + 1) * self.cell_size,
                        fill="gray", outline="darkgray"
                    )

        for particle in self.particles:
            intensity = 0.7 + 0.3 * math.sin(particle.x * 0.1 + particle.y * 0.1)
            blue = int(100 + 100 * intensity)
            green = int(150 + 50 * intensity)

            x1 = particle.x * self.cell_size - 2
            y1 = particle.y * self.cell_size - 2
            x2 = particle.x * self.cell_size + 2
            y2 = particle.y * self.cell_size + 2

            self.canvas.create_oval(
                x1, y1, x2, y2,
                fill=f"#{0:02x}{green:02x}{blue:02x}",
                outline=f"#{0:02x}{min(255, green + 50):02x}{min(255, blue + 50):02x}"
            )

        self.frame_count += 1
        current_time = self.root.tk.call('clock', 'milliseconds')
        if current_time - self.last_time >= 1000:
            self.fps = self.frame_count
            self.frame_count = 0
            self.last_time = current_time


        self.root.update()

    def run(self):
        def animate():
            self.step()
            self.draw()
            self.root.after(30, animate)

        animate()
        self.root.mainloop()


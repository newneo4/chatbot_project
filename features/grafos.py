import tkinter as tk
from collections import deque

class Grafos:
    def __init__(self, grid, cell_size=30):
        self.grid = grid
        self.rows = len(grid)
        self.cols = len(grid[0])
        self.cell_size = cell_size
        self.path = []

        self.root = tk.Tk()
        self.root.title("Busqueda del camino")
        self.canvas = tk.Canvas(self.root,
                                width=self.cols*self.cell_size,
                                height=self.rows*self.cell_size,
                                bg="white")
        self.canvas.pack()

    def neighbors(self, r, c):
        for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
            nr, nc = r+dr, c+dc
            if 0 <= nr < self.rows and 0 <= nc < self.cols:
                if self.grid[nr][nc] == 0:
                    yield nr, nc

    def bfs(self, start, end):
        queue = deque([start])
        visited = {start: None}
        while queue:
            node = queue.popleft()
            if node == end:
                break
            for neigh in self.neighbors(*node):
                if neigh not in visited:
                    visited[neigh] = node
                    queue.append(neigh)

        path = []
        current = end
        while current is not None:
            path.append(current)
            current = visited.get(current)
        path.reverse()
        self.path = path if path[0] == start else []

    def draw(self):
        self.canvas.delete("all")
        for r in range(self.rows):
            for c in range(self.cols):
                color = "black" if self.grid[r][c]==1 else "white"
                self.canvas.create_rectangle(
                    c*self.cell_size, r*self.cell_size,
                    (c+1)*self.cell_size, (r+1)*self.cell_size,
                    fill=color, outline="gray"
                )
        for r, c in self.path:
            self.canvas.create_rectangle(
                c*self.cell_size, r*self.cell_size,
                (c+1)*self.cell_size, (r+1)*self.cell_size,
                fill="green", outline="gray"
            )
        self.root.update()

    def run(self):
        self.draw()
        self.root.mainloop()

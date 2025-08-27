
import time
import random
from cell import Cell


class Maze:
    def __init__(self, x1, y1, num_rows, num_cols, cell_size_x, cell_size_y, win=None, seed=None):
        self._x1 = x1
        self._y1 = y1
        self._cols = num_cols
        self._rows = num_rows
        self._cell_size_x = cell_size_x
        self._cell_size_y = cell_size_y
        self._win = win
        self._create_cells() 
        self._break_entrance_and_exit()
        self._break_walls_r(0, 0)
        self._reset_cells_visited()
        self._solve()

        if seed:
            random.seed(seed)
            
    def _create_cells(self):
        self._cells = []
        for col in range(self._cols):
            self._cells.append([])
            for row in range(self._rows):
                self._cells[col].append(Cell(self._win))
        for col in range(self._cols):
            for row in range(self._rows):
                self._draw_cell(col, row)
        
        
        


    def _draw_cell(self, i, j):
        x1 = self._x1 + (self._cell_size_x * i)
        y1 = self._y1 + (self._cell_size_y * j)
        x2 = x1 + self._cell_size_x
        y2 = y1 + self._cell_size_y
        self._cells[i][j].draw(x1, y1, x2, y2)
        self._animate()

    def _break_entrance_and_exit(self):
        self._cells[0][0].has_top_wall = False
        self._draw_cell(0,0)
        self._cells[self._cols-1][self._rows-1].has_bottom_wall = False
        self._draw_cell(self._cols-1, self._rows-1)

    def _break_walls_r(self, i, j):
        self._cells[i][j].visited = True
        while True:
            visit = []
            
            if (i+1) < self._cols:
                if  self._cells[i+1][j].visited == False:
                    visit.append((i+1, j))
            if (j+1) < self._rows:
                if  self._cells[i][j+1].visited == False:
                    visit.append((i, j+1))

            if (i-1) >= 0 :
                if self._cells[i-1][j].visited == False:
                    visit.append((i-1, j))

            if (j-1) >= 0:
                if self._cells[i][j-1].visited == False:
                    visit.append((i, j-1))

            if len(visit) == 0:
                return
            
            direction = visit[random.randrange(len(visit))]

            if i < direction[0]:
                self._cells[i][j].has_right_wall = False
                self._draw_cell(i,j)
                self._cells[i+1][j].has_left_wall = False
            
            if i > direction[0]:
                self._cells[i][j].has_left_wall = False
                self._draw_cell(i,j)
                self._cells[i-1][j].has_right_wall = False

            if j < direction[1]:
                self._cells[i][j].has_bottom_wall = False
                self._draw_cell(i,j)
                self._cells[i][j+1].has_top_wall = False

            if j > direction[1]:
                self._cells[i][j].has_top_wall = False
                self._draw_cell(i,j)
                self._cells[i][j-1].has_bottom_wall = False


            self._break_walls_r(direction[0], direction[1])

    def _reset_cells_visited (self):
        for i in range (self._cols):
            for j in range (self._rows):
                self._cells[i][j].visited = False

    def _solve(self):
        self._solve_r(i=0, j=0)

    def _solve_r(self, i, j):
        self._animate()

        self._cells[i][j].visited = True

        if i == self._cols - 1 and j == self._rows-1:
            return True
        
        if (
            i < self._cols - 1
            and not self._cells[i][j].has_right_wall 
            and not self._cells[i+1][j].visited
        ):
            self._cells[i][j].draw_move(self._cells[i+1][j])
            if self._solve_r(i+1, j):
                return True
            else:
                self._cells[i][j].draw_move(self._cells[i+1][j], True)

        if (
            i > 0
            and not self._cells[i][j].has_left_wall 
            and not self._cells[i-1][j].visited
        ):
            self._cells[i][j].draw_move(self._cells[i-1][j])
            if self._solve_r(i-1, j):
                return True
            else:
                self._cells[i][j].draw_move(self._cells[i-1][j], True)

        if (
            j > 0
            and not self._cells[i][j].has_top_wall 
            and not self._cells[i][j-1].visited
        ):
            self._cells[i][j].draw_move(self._cells[i][j-1])
            if self._solve_r(i, j-1):
                return True
            else:
                self._cells[i][j].draw_move(self._cells[i][j-1], True)

        if (
            j < self._rows - 1
            and not self._cells[i][j].has_bottom_wall 
            and not self._cells[i][j+1].visited
        ):
            self._cells[i][j].draw_move(self._cells[i][j+1])
            if self._solve_r(i, j+1):
                return True
            else:
                self._cells[i][j].draw_move(self._cells[i][j+1], True)

        return False


    def _animate(self):
        if self._win is None:
            return
        self._win.redraw()
        time.sleep(0.05)
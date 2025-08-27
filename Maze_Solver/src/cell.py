from graphics import Line, Point

class Cell:
    def __init__(self,win=None):
        self.has_left_wall = True
        self.has_right_wall = True
        self.has_top_wall = True
        self.has_bottom_wall = True
        self._x1 = None
        self._y1 = None
        self._x2 = None
        self._y2 = None
        self._win = win 
        self.visited = False
    
    def draw(self,x1, y1, x2, y2):
        if self._win is None:
            return
        self._x1 = x1
        self._x2 = x2
        self._y1 = y1
        self._y2 = y2
        
        if self.has_left_wall:
            left = Line(Point(x1, y1), Point(x1, y2))
            self._win.draw_line(left, "black")
        else: 
            left = Line(Point(x1, y1), Point(x1, y2))
            self._win.draw_line(left, "white")
        
        if self.has_right_wall:
            right = Line(Point(x2, y1), Point(x2, y2))
            self._win.draw_line(right, "black")
        else: 
            right = Line(Point(x2, y1), Point(x2, y2))
            self._win.draw_line(right, "white")
        
        if self.has_top_wall:
            top = Line(Point(x1, y1), Point(x2, y1))
            self._win.draw_line(top, "black")
        else: 
            top = Line(Point(x1, y1), Point(x2, y1))
            self._win.draw_line(top, "white")
        
        if self.has_bottom_wall:
            bottom = Line(Point(x1, y2), Point(x2, y2))
            self._win.draw_line(bottom, "black")
        else: 
            bottom = Line(Point(x1, y2), Point(x2, y2))
            self._win.draw_line(bottom, "white")
        

    def draw_move(self, to_cell, undo=False):
        start = Point((self._x1 + self._x2)/2, (self._y1 + self._y2)/2)
        end = Point((to_cell._x1 + to_cell._x2)/2, (to_cell._y1 + to_cell._y2)/2)
        colour = "gray"
        if undo == False:
            colour = "red"
        self._win.draw_line(Line(start,end), colour)






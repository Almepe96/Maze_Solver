import random
from graphics import Window, Point
from cell import Cell
from maze import Maze

def main():
    win = Window(800, 600)

    M = Maze(150, 100, 10, 16, 25, 25, win, 28)
    


    win.wait_for_close()

    

main()
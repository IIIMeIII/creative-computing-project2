import pygame
import numpy as np
import sys
from random import randint
pygame.init()

class CellularAutomataGenerator:
    """
    Applies a cellular automaton to a randomly generated noise grid.
    This will be used to procedurally generate levels

    Params:
        arrayWidth (int): amount of columns
        arrayHeight (int): amount of rows
        density (int): initial percentage of walls
        iterations (int): how many times the noise grid will be fed 
                          through the cellular automaton
        noiseGrid (ndarray): 2d array filled with 0s and 1s to be fed through
                                      the cellular automaton
    """
    def __init__(self, arrayWidth, arrayHeight, density, iterations):
        """
        CellularAutomataGenerator class constructor

        Params:
            arrayWidth (int): amount of columns
            arrayHeight (int): amount of rows
            density (int): initial percentage of walls
            iterations (int): how many times the noise grid will be fed 
                                through the cellular automaton
        """
        self.arrayWidth = arrayWidth
        self.arrayHeight = arrayHeight
        self.density = density
        self.iterations = iterations

        np.set_printoptions(threshold=sys.maxsize)
    def genNoiseGrid(self):
        """
        populates a 2D array with 1s if entered density is less than 
        randomly generated number create a noise map. returns the array

        returns:
            ndarray: finished 2D noise grid
        """
        noiseGrid = np.zeros((self.arrayHeight, self.arrayWidth))

        # loop through array
        for row in range(self.arrayHeight):
            for col in range(self.arrayWidth):
                randomNum = randint(0, 100)
                if randomNum < self.density:
                    noiseGrid[row, col] = 1

        print("----------------------------- NOISE GRID -------------------------------")
        print(noiseGrid)
        print("------------------------------------------------------------------------")
        print("walls at start:", np.sum(noiseGrid))
        print("density:", self.density)
        return noiseGrid
    
    def applyCellularAutomata(self, inGrid):
        """
        applies cellular automata to the input noise grid for the entered
        number of times. higher iterations result in a smoother map

        returns:
            ndarray: 2D grid with a cellular automaton applied to it
        """
        outputGrid = inGrid.copy()  # take copy of entered noise grid
        for i in range(self.iterations):
            tempGrid = outputGrid.copy() # copy output grid to avoid changing original values
            # loop through grid
            for row in range(outputGrid.shape[0]):
                for col in range(outputGrid.shape[1]):
                    wallCount = 0   # how many of current cell's neighbours are walls
                    # loop through current cell's neighbours (left->right, top->bottom)
                    for dy in [-1, 0, 1]: 
                        for dx in [-1, 0, 1]:
                            if dx == 0 and dy == 0:
                                continue # skip center cell
                            # calculate neighbour coordinates
                            nx = col + dx
                            ny = row + dy
                            # check if within bounds
                            if 0 <= nx < outputGrid.shape[1] and 0 <= ny < outputGrid.shape[0]:
                                # check if current neighbour is a wall
                                if outputGrid[ny, nx] == 1:
                                    wallCount += 1
                            else:
                                # out of bounds neighbours become walls
                                wallCount += 1
                    # apply rule
                    if wallCount >= 5:
                        tempGrid[row, col] = 1 # wall
                    else:
                        tempGrid[row, col] = 0 # floor
            outputGrid = tempGrid
        print("----------------------------- CA GRID -------------------------------")
        print(outputGrid)
        print("---------------------------------------------------------------------")
        return outputGrid
    
    def drawGrid(self, surface, noiseGrid, tileSize):
        """
        renders the entered cellular automata grid as rectangles in the
        correct positions

        Args:
            surface (window): initialised display window
            tileSize (int): width and height of tiles
        """
        for row in range(noiseGrid.shape[0]):
            for col in range(noiseGrid.shape[1]):
                if noiseGrid[row, col] == 0:
                    colour = (255, 255, 255)
                else:
                    colour = (0, 0 , 0)
                pygame.draw.rect(surface, colour, 
                                (col * tileSize, row * tileSize, tileSize, tileSize))
                
    def collisionDetection(self, xPos, yPos):
        # ef is_walkable(self, x, y):
        # grid_x = x // TILE_SIZE
        # grid_y = y // TILE_SIZE
        # if 0 <= grid_x < self.width and 0 <= grid_y < self.height:
        #     return self.data[grid_y][grid_x] == 0
        # return False  # Out of bounds = not walkable
        pass
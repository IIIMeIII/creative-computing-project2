import pygame

class LogicButton:
    """
    This class acts as a parent class for all the logic buttons

    Attributes:
        xPos (int): the x position of the logic button
        yPos (int): the y position of the logic button
        buttonRect (object): stores the rectangular coordinates of the button
        maxInputs (int): maximum input a button can have
        numInputs (int): number of current inputs 
    """
    def __init__(self, xPos, yPos):
        """
        LogicButton class constructor

        Params:
            xPos (int): x position of the logic button rect
            yPos (int): y position of the logic button rect
        """
        self.xPos = xPos
        self.yPos = yPos
        self.buttonRect = pygame.Rect(self.xPos, self.yPos, 100, 100)
        self.maxInput = 2
        self.numInputs = 0

    def draw(self, surface):
        """
        Function that displays the button on the window at the passed in 
        x and y coordinates

        Params:
            surface (window): initialised display window
        """
        surface.blit(self.image, (self.buttonRect.x, self.buttonRect.y))
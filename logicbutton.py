import pygame

class LogicButton:
    """
    This class acts as a parent class for all the logic buttons

    Attributes:
        xPos (int): the x position of the logic button
        yPos (int): the y position of the logic button
        maxInputs (int): maximum input a button can have
        numInputs (int): number of current inputs
        inputComplete (bool): flag used to say the button has completed
        its logic calculation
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
        self.maxInput = 2
        self.numInputs = 0
        self.inputComplete = False
        self.calculated = False
        self.dialogueOption = ""
        
    def draw(self, surface):
        """
        Function that displays the button on the window at the passed in 
        x and y coordinates

        Params:
            surface (window): initialised display window
        """
        surface.blit(self.image, (self.buttonRect.x, self.buttonRect.y)) # type: ignore
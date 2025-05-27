import pygame
from logicButton import LogicButton

class AndButton(LogicButton):
    """
    Child class of the LogicButton Class

    Attributes:
        image (file): image used for the graphics of the button
        id (string): id to help differenciate between each logic button
    """
    def __init__(self, x_pos, y_pos):
        super().__init__(x_pos, y_pos)
        buttonGraphics =  pygame.image.load('images/buttons/and_button.png')
        self.image = buttonGraphics
        self.buttonRect = pygame.Rect(self.xPos, self.yPos, 
                                      buttonGraphics.get_width(), buttonGraphics.get_height())

    def calcOut(self, input1, input2):
        output = 0

        if input1 == 1 and input2 == 1:
            output = 1

        self.calculated = True
        self.outputResult = output
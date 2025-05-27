import pygame
from logicButton import LogicButton

class OrButton(LogicButton):
    def __init__(self, x_pos, y_pos):
        super().__init__(x_pos, y_pos)
        buttonGraphics =  pygame.image.load('images/buttons/or_button.png')
        self.image = buttonGraphics
        self.buttonRect = pygame.Rect(self.xPos, self.yPos, 
                                      buttonGraphics.get_width(), buttonGraphics.get_height())
    def calcOut(self, input1, input2):
        output = 0

        if input1 or input2:
            output = 1

        self.calculated = True
        self.outputResult = output
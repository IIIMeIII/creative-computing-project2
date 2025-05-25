import pygame
from logicButton import LogicButton

class NotButton(LogicButton):
    def __init__(self, xPos, yPos):
        super().__init__(xPos, yPos)
        buttonGraphics =  pygame.image.load('images/buttons/not_button.png')
        self.image = buttonGraphics
        self.buttonRect = pygame.Rect(self.xPos, self.yPos, 
                                      buttonGraphics.get_width(), buttonGraphics.get_height())
        self.maxInput = 1

    def calcOut(self, input1, input2 = None):
        output = not input1

        print("1: ", input1)
        print("output: ", output)
        self.calculated = True
        self.outputResult = output
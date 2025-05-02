import pygame
from LogicButton import LogicButton

class NotButton(LogicButton):
    def __init__(self, xPos, yPos):
        super().__init__(xPos, yPos)
        image = pygame.image.load('images/test_NOT.png')
        buttonGraphics =  pygame.transform.scale(image, (100, 100))
        self.image = buttonGraphics
        self.id = "not"
        self.maxInput = 1

    def calcOut(self, input1, input2 = None):
        output = not input1

        print("1: ", input1)
        print("output: ", output)

        return output
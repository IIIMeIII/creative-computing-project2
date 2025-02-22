import pygame
pygame.init()

SCREENWIDTH = 1500
SCREENHEIGHT = 800
SCREEN = pygame.display.set_mode((SCREENWIDTH, SCREENHEIGHT))
FONT = pygame.font.Font(None, 32)
pygame.display.set_caption("CCP2 test")

SPEED = 7
FRAMES = 60
CLOCK = pygame.time.Clock()

testButton1Img = pygame.image.load('images/test_button.png')
testButton2Img = pygame.image.load('images/test_button_2.png')

testButton1 = pygame.transform.scale(testButton1Img, (100, 30))
testButton2 = pygame.transform.scale(testButton2Img, (100, 30))

# button class
class Button:
    def __init__(self, x, y, image): # assign object properties
        self.image = image
        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)
        self.clicked = False


    def draw(self):
        action = False
        mousePos = pygame.mouse.get_pos()

        if self.rect.collidepoint(mousePos):
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                self.clicked = True
                action = True
        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False;
        
        SCREEN.blit(self.image, (self.rect.x, self.rect.y))

        return action

class NotButton:
    def __init__(self):
        image = pygame.image.load('images/test_NOT.png')
        buttonGraphics =  pygame.transform.scale(image, (100, 100))

        self.image = buttonGraphics
        self.buttonRect = pygame.Rect(SCREENWIDTH/2 - 200, SCREENHEIGHT/2 - 350, 100, 100)
        self.id = "not"

    def draw(self):
        SCREEN.blit(self.image, (self.buttonRect.x, self.buttonRect.y))

    def calcOut(self, input1):
        output = 0

        if input1 == 1:
            output = 0
        else:
            output = 1

        print("1: ", input1)
        print("output: ", output)

        return output

    def returnRect(self):
        return self.buttonRect
    
    def returnID(self):
        return self.id
    
class AndButton:
    def __init__(self):
        image = pygame.image.load('images/test_AND.png')
        buttonGraphics =  pygame.transform.scale(image, (100, 100))

        self.image = buttonGraphics
        self.buttonRect = pygame.Rect(SCREENWIDTH/2 + 500, SCREENHEIGHT/2 - 200, 100, 100)
        self.id = "and"

    def draw(self):
        SCREEN.blit(self.image, (self.buttonRect.x, self.buttonRect.y))

    def calcOut(self, input1, input2):
        output = 0

        if input1 == 1 and input2 == 1:
            output = 1
        else:
            output = 0

        print("1: ", input1)
        print("2: ", input2)
        print("output: ", output)

        return output

    def returnRect(self):
        return self.buttonRect
    
    def returnID(self):
        return self.id
    
class OrButton:
    def __init__(self):
        image = pygame.image.load('images/test_OR.png')
        buttonGraphics =  pygame.transform.scale(image, (100, 100))

        self.image = buttonGraphics
        self.buttonRect = pygame.Rect(SCREENWIDTH/2 + 500, SCREENHEIGHT/2 + 150, 100, 100)
        self.id = "or"

    def draw(self):
        SCREEN.blit(self.image, (self.buttonRect.x, self.buttonRect.y))

    def calcOut(self, input1, input2):
        output = 0

        if input1 or input2:
            output = 1
        else:
            output = 0

        print("1: ", input1)
        print("2: ", input2)

        return output

    def returnRect(self):
        return self.buttonRect
    
    def returnID(self):
        return self.id

class NandButton:
    def __init__(self):
        image = pygame.image.load('images/test_NAND.png')
        buttonGraphics =  pygame.transform.scale(image, (100, 100))

        self.image = buttonGraphics
        self.buttonRect = pygame.Rect(SCREENWIDTH/2 - 200, SCREENHEIGHT/2 - 50, 100, 100)
        self.id = "nand"

    def draw(self):
        SCREEN.blit(self.image, (self.buttonRect.x, self.buttonRect.y))

    def calcOut(self, input1, input2):
        output = 0

        if input1 == 1 and input2 == 1:
            output = 0
        else:
            output = 1

        print("1: ", input1)
        print("2: ", input2)
        print("output: ", output)

        return output

    def returnRect(self):
        return self.buttonRect
    
    def returnID(self):
        return self.id
    
class NorButton:
    def __init__(self):
        image = pygame.image.load('images/test_NOR.png')
        buttonGraphics =  pygame.transform.scale(image, (100, 100))

        self.image = buttonGraphics
        self.buttonRect = pygame.Rect(SCREENWIDTH/2 - 200, SCREENHEIGHT/2 + 250, 100, 100)
        self.id = "nor"

    def draw(self):
        SCREEN.blit(self.image, (self.buttonRect.x, self.buttonRect.y))

    def calcOut(self, input1, input2):
        output = 0

        if input1 or input2:
            output = 0
        else:
            output = 1

        print("1: ", input1)
        print("2: ", input2)
        print("output: ", output)

        return output

    def returnRect(self):
        return self.buttonRect
    
    def returnID(self):
        return self.id
    
class Player:
    def __init__(self):
        image = pygame.image.load('images/test_player.png')
        playerGraphics = pygame.transform.scale(image, (80, 80))

        self.image = playerGraphics
        self.playerRect = pygame.Rect(0, 0, 80, 80)

    def movement(self):
        keys = pygame.key.get_pressed()
        # up
        if keys[pygame.K_w] and self.playerRect.y - SPEED > 0 :
            self.playerRect.y -= SPEED
        # left
        if keys[pygame.K_a] and self.playerRect.x - SPEED > 0:
            self.playerRect.x -= SPEED
        # down
        if keys[pygame.K_s] and self.playerRect.y + SPEED  + self.playerRect.height< SCREENHEIGHT:
            self.playerRect.y += SPEED
        # right
        if keys[pygame.K_d] and self.playerRect.x + SPEED + self.playerRect.width < SCREENWIDTH:
            self.playerRect.x += SPEED

    def draw(self):
        SCREEN.blit(self.image, (self.playerRect.x, self.playerRect.y))

    def returnRect(self):
        return self.playerRect

def inputSurface(buttonId):
    # test option screen
    testSurface = pygame.Surface((600, 300))
    testSurface.fill((255, 255, 255))

    if buttonId == "and" or buttonId == "or" or buttonId == "nand" or buttonId == "nor":
        textSurf = FONT.render("you have to choose 2 inputs", True, (0))
    else:
        textSurf = FONT.render("you have to choose 1 input", True, (0))
    
    SCREEN.blit(testSurface, (SCREENWIDTH/2 - 300, SCREENHEIGHT/2 - 150))
    SCREEN.blit(textSurf, (SCREENWIDTH/2 - 150, SCREENHEIGHT/2 - 150))

# main loop     
def main():
    running = True
    numInputs = 0 

    player = Player()
    yer = Button(550, 350, testButton1)
    ner = Button(750, 350, testButton2)

    notButton = NotButton()
    norButton = NorButton()
    nandButton = NandButton()
    andButton = AndButton()
    orButton = OrButton()
    
    tempList = [notButton, norButton, nandButton, andButton, orButton]

    while running:
        events = pygame.event.get()
        CLOCK.tick(FRAMES)

        for event in events:
            if event.type == pygame.QUIT:
                running = False

        # fill screen with colour
        SCREEN.fill((249, 153, 203))

        #draw buttons
        for button in tempList:
            button.draw()

        # test class player
        player.draw()
        player.movement()

        # collision test
        for button in tempList:
            if player.returnRect().colliderect(button.returnRect()):
                if button.returnID() == "and" or button.returnID() == "or" or button.returnID() == "nand" or button.returnID() == "nor":
                    maxInput = 2
                else:
                    maxInput = 1

                if (button.returnID() == "and" or button.returnID() == "or" or button.returnID() == "nand" or button.returnID() == "nor") and numInputs != maxInput:
                    inputSurface(button.returnID())
                    if yer.draw():
                        print("yer")
                        numInputs += 1
                        print(numInputs)
                    if ner.draw():
                        print("ner")

                elif button.returnID() == "not" and numInputs != maxInput:
                    inputSurface(button.returnID())
                    if yer.draw():
                        print("yer")
                        numInputs += 1
                        print(numInputs)
                    if ner.draw():
                        print("ner")
        
        pygame.display.update()
        
    # break loop and exit program
    pygame.quit();

# only occurs when file is run directly
if __name__ == "__main__":
    main();
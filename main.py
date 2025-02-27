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
        SCREEN.blit(self.image, (self.rect.x, self.rect.y))
    
    def getAction(self):
        action = False
        mousePos = pygame.mouse.get_pos()

        if self.rect.collidepoint(mousePos):
            if pygame.mouse.get_pressed()[0] == 1 and self.clicked == False:
                self.clicked = True
                action = True
        if pygame.mouse.get_pressed()[0] == 0:
            self.clicked = False;

        return action

class LogicButton:
    def __init__(self, x_pos, y_pos):
        self.x_pos = x_pos
        self.y_pos = y_pos
        self.buttonRect = pygame.Rect(self.x_pos, self.y_pos, 100, 100)
        self.maxInput = 2
        self.numInputs = 0

    def draw(self):
        SCREEN.blit(self.image, (self.buttonRect.x, self.buttonRect.y))

    def returnRect(self):
        return self.buttonRect

    def returnID(self):
        return self.id
        

class NotButton(LogicButton):
    def __init__(self, x_pos, y_pos):
        super().__init__(x_pos, y_pos)
        image = pygame.image.load('images/test_NOT.png')
        buttonGraphics =  pygame.transform.scale(image, (100, 100))
        self.image = buttonGraphics
        self.id = "not"
        self.maxInput = 1

    def calcOut(self, input1):
        output = not input1

        print("1: ", input1)
        print("output: ", output)

        return output
    
class AndButton(LogicButton):
    def __init__(self, x_pos, y_pos):
        super().__init__(x_pos, y_pos)
        image = pygame.image.load('images/test_AND.png')
        buttonGraphics =  pygame.transform.scale(image, (100, 100))
        self.image = buttonGraphics
        self.id = "and"

    def calcOut(self, input1, input2):
        output = 0

        if input1 == 1 and input2 == 1:
            output = 1

        print("1: ", input1)
        print("2: ", input2)
        print("output: ", output)

        return output
    
class OrButton(LogicButton):
    def __init__(self, x_pos, y_pos):
        super().__init__(x_pos, y_pos)
        image = pygame.image.load('images/test_OR.png')
        buttonGraphics =  pygame.transform.scale(image, (100, 100))
        self.image = buttonGraphics
        self.id = "or"

    def calcOut(self, input1, input2):
        output = 0

        if input1 or input2:
            output = 1

        print("1: ", input1)
        print("2: ", input2)

        return output

class NandButton(LogicButton):
    def __init__(self, x_pos, y_pos):
        super().__init__(x_pos, y_pos)
        image = pygame.image.load('images/test_NAND.png')
        buttonGraphics =  pygame.transform.scale(image, (100, 100))
        self.image = buttonGraphics
        self.id = "nand"

    def calcOut(self, input1, input2):
        output = 0

        if not (input1 == 1 and input2 == 1):
            output = 1

        print("1: ", input1)
        print("2: ", input2)
        print("output: ", output)

        return output
    
class NorButton(LogicButton):
    def __init__(self, x_pos, y_pos):
        super().__init__(x_pos, y_pos)
        image = pygame.image.load('images/test_NOR.png')
        buttonGraphics =  pygame.transform.scale(image, (100, 100))
        self.image = buttonGraphics
        self.id = "nor"

    def calcOut(self, input1, input2):
        output = 0

        if not (input1 or input2):
            output = 1

        print("1: ", input1)
        print("2: ", input2)
        print("output: ", output)

        return output
    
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

    notButton = NotButton(SCREENWIDTH/2 - 200, SCREENHEIGHT/2 - 350)
    norButton = NorButton(SCREENWIDTH/2 - 200, SCREENHEIGHT/2 + 250)
    nandButton = NandButton(SCREENWIDTH/2 - 200, SCREENHEIGHT/2 - 50)
    andButton = AndButton(SCREENWIDTH/2 + 500, SCREENHEIGHT/2 - 200)
    orButton = OrButton(SCREENWIDTH/2 + 500, SCREENHEIGHT/2 + 150)
    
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
            if not (player.returnRect().colliderect(button.returnRect())):
                button.numInputs = 0
                continue

            if button.numInputs != button.maxInput:
                inputSurface(button.returnID())
                yer.draw()
                ner.draw()
                if yer.getAction():
                    print("yer")
                    button.numInputs += 1
                    print(button.numInputs)
                if ner.getAction():
                    print("ner")
                break
        
        pygame.display.update()
        
    # break loop and exit program
    pygame.quit();

# only occurs when file is run directly
if __name__ == "__main__":
    main();
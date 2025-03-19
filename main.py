import pygame
import button
import andbutton
import orbutton
import notbutton
import nandbutton
import norbutton
pygame.init()

SCREENWIDTH = 1500
SCREENHEIGHT = 800
SCREEN = pygame.display.set_mode((SCREENWIDTH, SCREENHEIGHT))
FONT = pygame.font.Font(None, 32)
BGCOLOUR = (249, 153, 203)
pygame.display.set_caption("CCP2 test")

FRAMES = 60
CLOCK = pygame.time.Clock()

testButton1Img = pygame.image.load('images/test_button.png')
testButton2Img = pygame.image.load('images/test_button_2.png')

testButton1 = pygame.transform.scale(testButton1Img, (100, 30))
testButton2 = pygame.transform.scale(testButton2Img, (100, 30))

class Player:
    def __init__(self):
        image = pygame.image.load('images/test_player.png')
        playerGraphics = pygame.transform.scale(image, (100, 100))

        self.image = playerGraphics
        self.playerRect = pygame.Rect(0, 0, 100, 100)
        self.input = [None, None]
        self.speed = 10

    def movement(self):
        keys = pygame.key.get_pressed()
        # up
        if keys[pygame.K_w] and self.playerRect.y - self.speed > 0 :
            self.playerRect.y -= self.speed
        # left
        if keys[pygame.K_a] and self.playerRect.x - self.speed > 0:
            self.playerRect.x -= self.speed
        # down
        if keys[pygame.K_s] and self.playerRect.y + self.speed  + self.playerRect.height< SCREENHEIGHT:
            self.playerRect.y += self.speed
        # right
        if keys[pygame.K_d] and self.playerRect.x + self.speed + self.playerRect.width < SCREENWIDTH:
            self.playerRect.x += self.speed

    def draw(self):
        SCREEN.blit(self.image, (self.playerRect.x, self.playerRect.y))

def inputSurface(logicButton, button0, button1):
    # test option screen
    inputSurf = pygame.Surface((600, 300))
    inputSurf.fill((255, 255, 255))
    
    inputsLeft = FONT.render("you have " + str(logicButton.maxInput) + " input(s) left", True, (0))
    
    SCREEN.blit(inputSurf, (SCREENWIDTH/2 - 300, SCREENHEIGHT/2 - 150))
    SCREEN.blit(inputsLeft, (SCREENWIDTH/2 - 150, SCREENHEIGHT/2 - 150))
    button0.draw(SCREEN)
    button1.draw(SCREEN)

def drawGrid():
    gridSize = 100

    for i in range(0, SCREENWIDTH, gridSize):
        for j in range(0, SCREENHEIGHT, gridSize):
            block = pygame.Rect(i, j, gridSize, gridSize)
            pygame.draw.rect(SCREEN, (255), block, 1)

def testLvl(plyr):
    andBtn = andbutton.AndButton(SCREENWIDTH/2 - 250, SCREENHEIGHT/2 - 140)
    notBtn = notbutton.NotButton(SCREENWIDTH/2 - 250, SCREENHEIGHT/2 + 20)
    orBtn = orbutton.OrButton(SCREENWIDTH/2 + 100, SCREENHEIGHT/2 - 30)

    button0 = button.Button(550, 350, testButton1)
    button1 = button.Button(750, 350, testButton2)

    player = plyr

    btnList = [andBtn, notBtn, orBtn]

    yer = pygame.draw.lines(SCREEN, (0), False, ((andBtn.buttonRect.x + andBtn.buttonRect.width / 2, andBtn.buttonRect.y + andBtn.buttonRect.height / 2), 
                                                 (orBtn.buttonRect.x + orBtn.buttonRect.width / 2, orBtn.buttonRect.y + orBtn.buttonRect.height / 2)), 5
    )

    for buttons in btnList:
        buttons.draw(SCREEN)

    for buttons in btnList:
        if not (player.playerRect.colliderect(buttons.buttonRect)):
                buttons.numInputs = 0
                continue

        if buttons.numInputs != buttons.maxInput:
            inputSurface(buttons, button0, button1)

            if button0.getAction():
                buttons.numInputs += 1
                player.input[buttons.numInputs - 1] = 0
                print("input: ", player.input)
            if button1.getAction():
                buttons.numInputs += 1
                player.input[buttons.numInputs - 1] = 1
                print("input: ", player.input)
    
        if buttons.numInputs == buttons.maxInput:
            buttons.calcOut(player.input[0], player.input[1])
            buttons.numInputs = 0

        # if buttons.buttonRect.colliderect(yer):
        #     player.input[0] = buttons.calcOut()
        #     print("yer")

# main loop     
def main():
    running = True

    player = Player()
    yer = button.Button(550, 350, testButton1)
    ner = button.Button(750, 350, testButton2)

    notButton = notbutton.NotButton(SCREENWIDTH/2 - 200, SCREENHEIGHT/2 - 350)
    norButton = norbutton.NorButton(SCREENWIDTH/2 - 200, SCREENHEIGHT/2 + 250)
    nandButton = nandbutton.NandButton(SCREENWIDTH/2 - 200, SCREENHEIGHT/2 - 50)
    andButton = andbutton.AndButton(SCREENWIDTH/2 + 500, SCREENHEIGHT/2 - 200)
    orButton = orbutton.OrButton(SCREENWIDTH/2 + 500, SCREENHEIGHT/2 + 150)

    tempList = [notButton, norButton, nandButton, andButton, orButton]

    while running:
        events = pygame.event.get()
        CLOCK.tick(FRAMES)

        for event in events:
            if event.type == pygame.QUIT:
                running = False

        # fill screen with colour
        SCREEN.fill(BGCOLOUR)
        drawGrid()

        #draw buttons
        for buttons in tempList:
            buttons.draw(SCREEN)
        # test class player
        player.draw()
        # testLvl(player)

        player.movement()

        # collision test
        for buttons in tempList:
            if not (player.playerRect.colliderect(buttons.buttonRect)):
                buttons.numInputs = 0
                continue

            if buttons.numInputs != buttons.maxInput:
                inputSurface(buttons, yer, ner)

                if yer.getAction():
                    buttons.numInputs += 1
                    player.input[buttons.numInputs - 1] = 0
                    print("input: ", player.input)
                if ner.getAction():
                    buttons.numInputs += 1
                    player.input[buttons.numInputs - 1] = 1
                    print("input: ", player.input)
        
            if buttons.numInputs == buttons.maxInput:
                buttons.calcOut(player.input[0], player.input[1])
                buttons.numInputs = 0
                
        pygame.display.update()
        
    # break loop and exit program
    pygame.quit();

# only occurs when file is run directly
if __name__ == "__main__":
    main();
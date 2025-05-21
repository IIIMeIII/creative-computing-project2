import pygame
import random
from button import Button
from player import Player
from andButton import AndButton
from nandButton import NandButton
from orButton import OrButton
from norButton import NorButton
from notButton import NotButton
from cellularAutomataGenerator import CellularAutomataGenerator as cag
pygame.init()

BASEWIDTH = 256
BASEHEIGHT = 133
TILESIZE = 6
SCREENWIDTH = BASEWIDTH * TILESIZE 
SCREENHEIGHT = BASEHEIGHT * TILESIZE  
SCREEN = pygame.display.set_mode((SCREENWIDTH, SCREENHEIGHT))

FONT = pygame.font.Font(None, 32)
BGCOLOUR = (255, 255, 255)
pygame.display.set_caption("CCP2 test")

FRAMES = 60
CLOCK = pygame.time.Clock()

#---------- MENU IMAGES ----------#
MENUIMAGE = pygame.image.load("images/backgrounds/menu_bg.png")
HTPIMAGES = [pygame.image.load("images/backgrounds/HTP_menu_bg.png"), 
             pygame.image.load("images/backgrounds/HTP2_menu_bg.png"), 
             pygame.image.load("images/backgrounds/HTP3_menu_bg.png")]
PAUSEIMAGE = pygame.image.load("images/backgrounds/pause_menu_bg.png")
CONTROLSIMAGE = pygame.image.load("images/backgrounds/controls_menu_bg.png")
BLANKMENU = pygame.image.load("images/backgrounds/blank_menu_bg.png")

#---------- MENU IMAGES ----------#
playButton = Button(SCREENWIDTH / 2 - 100, SCREENHEIGHT / 2, None, pygame.image.load("images/buttons/play_button.png"))
HTPButton = Button(SCREENWIDTH / 2 - 100, SCREENHEIGHT / 2 + 100, None, pygame.image.load("images/buttons/HTP_button.png"))
nextButton = Button(SCREENWIDTH - 200, SCREENHEIGHT - 60, None, pygame.image.load("images/buttons/next_button.png"))
backButton = Button(0, SCREENHEIGHT - 60, None, pygame.image.load("images/buttons/back_button.png"))
controlsButton = Button(SCREENWIDTH / 2 - 100, SCREENHEIGHT / 2 + 200, None, pygame.image.load("images/buttons/controls_button.png"))
reloadButton = Button(SCREENWIDTH / 2 - 100, SCREENHEIGHT / 2 + 100, None, pygame.image.load("images/buttons/reload_button.png"))
quitButton = Button(SCREENWIDTH / 2 - 100, SCREENHEIGHT / 2 + 200, None, pygame.image.load("images/buttons/quit_button.png"))
scene1Button = Button(300, SCREENHEIGHT / 2 - 150, None, pygame.image.load("images/buttons/scene1_button.png"))
scene2Button = Button(SCREENWIDTH - 600, SCREENHEIGHT / 2 - 150, None, pygame.image.load("images/buttons/scene2_button.png"))

#---------- CELLULAR AUTOMATON ----------#
cellularAutomaton = cag(BASEWIDTH, BASEHEIGHT, 60, 13)
noiseMap = cellularAutomaton.genNoiseArray()
cellularMap = cellularAutomaton.applyCellularAutomata(noiseMap)

#---------- FUNCTIONS ----------#
def drawTxt(text, textColour, font, xPos, yPos):
    txt = font.render(text, False, textColour)
    SCREEN.blit(txt, (xPos, yPos))

def inputSurface(logicButton, button0, button1):
    # test option screen
    input0 = False
    input1 = False
    inputSurf = pygame.Surface((600, 300))
    inputSurf.fill((255, 255, 255))
    
    inputsLeft = FONT.render("you have " + str(logicButton.maxInput) + " input(s)", True, (0))
    
    SCREEN.blit(inputSurf, (SCREENWIDTH/2 - 300, SCREENHEIGHT/2 - 150))
    drawTxt(text = "you have " + str(logicButton.maxInput) + " input(s)", 
            textColour = (0, 0, 0), font = FONT, 
            xPos = SCREENWIDTH/2 - 150,  yPos = SCREENHEIGHT/2 - 150)
    button0.draw(SCREEN)
    button1.draw(SCREEN)

    if button0.pressed():
        input0 = True
    elif button1.pressed():
        input1 = True

    return input0, input1

def isSafeSpawn(cellularArray, row, col):
    for dy in [-1, 0, 1]: 
        for dx in [-1, 0, 1]: 
            if dx == 0 and dy == 0:
                continue # skip center cell
            # calculate neighbour coordinates
            nx = col + dx
            ny = row + dy 
            # check if neighbour is in bounds
            if 0 <= ny < cellularArray.shape[0] and 0 <= nx < cellularArray.shape[1]:
                # if surrounding neighbours are walls, area is not a safe place to spawn
                # the player
                if cellularArray[ny, nx] == 1:
                    return False
    return True

def displayButtons(buttonArray):
    for buttons in buttonArray:
        buttons.draw(SCREEN)  

def playerStartPositions(cellularArray):
    validPositions = []
    for row in range(cellularArray.shape[0]): # y: rows
        for col in range(cellularArray.shape[1]): # x: columns
            if cellularArray[row, col] == 0 and isSafeSpawn(cellularArray, row, col):
                validPositions.append((col, row))

    if not validPositions:
        print("naur valid spots")
    return validPositions

def findButtonPos(validSpots, numButtons):
    availableSpots = min(numButtons, len(validSpots))
    return random.sample(validSpots, availableSpots)

allButtonTypes = [NotButton, NorButton, NandButton, AndButton, OrButton]
allButtons = []

allPlayerPositions = playerStartPositions(cellularMap)
allButtonPositions = findButtonPos(allPlayerPositions, 5)
playerPos = random.choice(allPlayerPositions)
# print("Got player position:", playerPos)
print("button positions:", allButtonPositions)

for col, row in allButtonPositions:
    buttonType = random.choice(allButtonTypes)
    button = buttonType(col * TILESIZE, row * TILESIZE)
    allButtons.append(button)

# main loop     
def main():
    running = True
    player = Player(playerPos[0] * TILESIZE, playerPos[1] * TILESIZE)
    button0 = Button(550, 350, 0)
    button1 = Button(750, 350, 1)

    state = 0
    HTPmenuIndex = 0

    while running:
        events = pygame.event.get()
        keys = pygame.key.get_pressed()

        CLOCK.tick(FRAMES)

        for event in events:
            if event.type == pygame.QUIT:
                running = False
        #---------- MAIN MENU ----------#
        if state == 0:
            currentButtons = [playButton, HTPButton, controlsButton]
            SCREEN.blit(MENUIMAGE, (0, 0))
            
            displayButtons(currentButtons)

            if HTPButton.pressed():
                state = 1
            elif controlsButton.pressed():
                state = 2
            elif playButton.pressed():
                state = 3
        #---------- HOW TO PLAY MENU ----------#
        elif state == 1:
            currentButtons = [backButton, nextButton]
            SCREEN.blit(HTPIMAGES[HTPmenuIndex], (0, 0))
            if keys[pygame.K_ESCAPE]:
                state = 0
                
            displayButtons(currentButtons)

            if backButton.pressed() and HTPmenuIndex != 0:
                print("pressed back")
                HTPmenuIndex -= 1
                print("menu index", HTPmenuIndex)
            elif nextButton.pressed() and HTPmenuIndex < len(HTPIMAGES) - 1:                                      
                print("pressed next")
                HTPmenuIndex += 1
                print("length of array:", len(HTPIMAGES))
                print("menu index", HTPmenuIndex)
        #---------- CONTROLS MENU ----------#
        elif state == 2:
            SCREEN.blit(CONTROLSIMAGE, (0, 0))
            if keys[pygame.K_ESCAPE]:
                HTPmenuIndex = 0
                state = 0
        #---------- SCENE PICKER MENU ----------#
        elif state == 3:
            currentButtons = [scene1Button, scene2Button]
            SCREEN.blit(BLANKMENU, (0, 0))

            if keys[pygame.K_ESCAPE]:
                state = 0
            displayButtons(currentButtons)

            if scene1Button.pressed():
                state = 4
            elif scene2Button.pressed():
                state = 5
        #---------- MAIN GAME ----------#
        elif state == 4:

            # fill screen with colour
            if keys[pygame.K_p]:
                print("trying to pause")
                state = 4

            SCREEN.fill(BGCOLOUR)
            cellularAutomaton.drawGrid(SCREEN, cellularMap, TILESIZE)
            
            #draw buttons
            displayButtons(allButtons)
            # test class player
            player.draw(SCREEN)
            
            player.movement(SCREENWIDTH, SCREENHEIGHT, cellularAutomaton.tiles, cellularMap)

            # collision test
            for buttons in allButtons:
                if not (player.playerRect.colliderect(buttons.buttonRect)):
                    buttons.numInputs = 0
                    continue
                if buttons.numInputs != buttons.maxInput:
                    input0, input1 = inputSurface(buttons, button0, button1)
                    if input0:
                        buttons.numInputs += 1
                        player.input[buttons.numInputs - 1] = 0 # type: ignore
                        print("input: ", player.input)
                    elif input1:
                        buttons.numInputs += 1
                        player.input[buttons.numInputs - 1] = 1 # type: ignore
                        print("input: ", player.input)
            
                if buttons.numInputs == buttons.maxInput:
                    buttons.calcOut(player.input[0], player.input[1])
                    buttons.numInputs = 0
        #---------- PAUSE MENU ----------#
        elif state == 5:
            currentButtons = [reloadButton, quitButton]
            SCREEN.blit(PAUSEIMAGE, (0, 0))
            # backButton = Button(0, 0, None, backButtonImmage)
            # backButton.draw(SCREEN)
            if keys[pygame.K_ESCAPE]:
                state = 3

            displayButtons(currentButtons)
            # if reloadButton.pressed():
            #     have function that does all the cellular stuff and player + buttons positions
            #     state = 2    
            # elif quitButton.pressed():
            #     state = 0 
        pygame.display.update()
        
    # break loop and exit program
    pygame.quit()

# only occurs when file is run directly
if __name__ == "__main__":
    main()
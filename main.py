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
from dialogueReader import DialogueReader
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

#---------- MENU BUTTONS ----------#
playButton = Button(SCREENWIDTH / 2 - 100, SCREENHEIGHT / 2, None, pygame.image.load("images/buttons/play_button.png"))
HTPButton = Button(SCREENWIDTH / 2 - 100, SCREENHEIGHT / 2 + 100, None, pygame.image.load("images/buttons/HTP_button.png"))
nextButton = Button(SCREENWIDTH - 200, SCREENHEIGHT - 60, None, pygame.image.load("images/buttons/next_button.png"))
backButton = Button(0, SCREENHEIGHT - 60, None, pygame.image.load("images/buttons/back_button.png"))
controlsButton = Button(SCREENWIDTH / 2 - 100, SCREENHEIGHT / 2 + 200, None, pygame.image.load("images/buttons/controls_button.png"))
reloadButton = Button(SCREENWIDTH / 2 - 100, SCREENHEIGHT / 2 + 100, None, pygame.image.load("images/buttons/reload_button.png"))
quitButton = Button(SCREENWIDTH / 2 - 100, SCREENHEIGHT / 2 + 200, None, pygame.image.load("images/buttons/quit_button.png"))
scene1Button = Button(300, SCREENHEIGHT / 2 - 150, None, pygame.image.load("images/buttons/scene1_button.png"))
scene2Button = Button(SCREENWIDTH - 600, SCREENHEIGHT / 2 - 150, None, pygame.image.load("images/buttons/scene2_button.png"))

#---------- IN GAME BUTTONS ----------#
button0 = Button(SCREENWIDTH / 2 - 248, SCREENHEIGHT / 2 - 39, 0)
button1 = Button(SCREENWIDTH / 2 + 12, SCREENHEIGHT / 2 - 39, 1)
confirmButton = Button(SCREENWIDTH / 2 - 120, SCREENHEIGHT / 2, None, pygame.image.load("images/buttons/next_button.png"))

#---------- FUNCTIONS ----------#
def drawTxt(text, textColour, font, xPos, yPos):
    txt = font.render(text, False, textColour)
    SCREEN.blit(txt, (xPos, yPos))

def inputSurface(logicButton, button0, button1):
    # test option screen
    input0 = False
    input1 = False
    pygame.draw.rect(SCREEN, (0, 0, 0), (SCREENWIDTH/2 - 300, SCREENHEIGHT/2 - 150, 600, 300))
    pygame.draw.rect(SCREEN, (255, 255, 255), (SCREENWIDTH/2 - 290, SCREENHEIGHT/2 - 140, 580, 280))
    
    drawTxt(text = "you have " + str(logicButton.maxInput) + " input(s)", 
            textColour = (0, 0, 0), font = FONT, 
            xPos = SCREENWIDTH/2 - 130,  yPos = SCREENHEIGHT/2 - 120)
    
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

def displayDialogueOption(button):
    pygame.draw.rect(SCREEN, (0, 0, 0), (SCREENWIDTH/2 - 300, SCREENHEIGHT/2 - 150, 600, 300))
    pygame.draw.rect(SCREEN, (255, 255, 255), (SCREENWIDTH/2 - 290, SCREENHEIGHT/2 - 140, 580, 280))

    confirmButton.draw(SCREEN)

    drawTxt(text = button.dialogueOption[2:], textColour = (0, 0, 0), 
            font = FONT, xPos = SCREENWIDTH/2 - 270,  yPos = SCREENHEIGHT/2 - 100)
    
    if confirmButton.pressed():
        return True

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

# main loop     
def main():
    #---------- CELLULAR AUTOMATON ----------#
    cellularAutomaton = cag(BASEWIDTH, BASEHEIGHT, 60, 15)
    noiseMap = cellularAutomaton.genNoiseArray()
    cellularMap = cellularAutomaton.applyCellularAutomata(noiseMap)

    #---------- GAME SETUP ----------#
    allButtonTypes = [NotButton, NorButton, NandButton, AndButton, OrButton]
    allButtons = []

    scene1Options = ["o1be honest, I don't know where this is", 
                     "o2lie and pretend I've heard of this place", 
                     "o3acknowledge and change the topic"]
    
    scene2Options = ["I need to get to a shop and tell someone I'm not safe", 
                     "I need to trick him into thinking I live somewhere else", 
                     "Make it obvious that I don't want to talk anymore, maybe he will go away",
                     "Maybe I could get to a friend's house", 
                     "I need to lose this guy quick! Can I get away from him fast enough?"]
    
    allPlayerPositions = playerStartPositions(cellularMap)
    playerPos = random.choice(allPlayerPositions)

    #---------- VARIABLES ----------#
    running = True
    player = Player(playerPos[0] * TILESIZE, playerPos[1] * TILESIZE)

    state = 0
    HTPmenuIndex = 0
    scenarioNum = 0
    numDialogueOptions = 0
    scenarioFile = None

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
                HTPmenuIndex -= 1
            elif nextButton.pressed() and HTPmenuIndex < len(HTPIMAGES) - 1:                                      
                HTPmenuIndex += 1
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
                scenarioFile = "scenario dialogue/scene1.dlg"
                scenarioNum = 1
                numDialogueOptions = len(scene1Options)
                reader = DialogueReader(scenarioFile, scenarioNum)

            # elif scene2Button.pressed():
            #     state = 6
            allButtonPositions = findButtonPos(allPlayerPositions, numDialogueOptions)

            for col, row in allButtonPositions:  
                buttonType = random.choice(allButtonTypes)
                button = buttonType(col * TILESIZE, row * TILESIZE)
                print(button.dialogueOption)
                allButtons.append(button)

            for i in range(numDialogueOptions):
                    allButtons[i].dialogueOption = scene1Options[i]
                    print(allButtons[i].dialogueOption)
        #---------- PRE MAIN GAME ----------#
        elif state == 4:
            reader.updateLine(keys[pygame.K_SPACE])
            # print("current text", reader.contentText)
            SCREEN.fill(BGCOLOUR)
            reader.drawWindow(SCREEN, SCREENWIDTH, SCREENHEIGHT, FONT)

            if reader.endDialogue:
                state = 5
        #---------- MAIN GAME ----------#
        elif state == 5:
            if keys[pygame.K_p]:
                print("trying to pause")
                state = 8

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
                if buttons.numInputs != buttons.maxInput and not buttons.calculated:
                    input0, input1 = inputSurface(buttons, button0, button1)
                    if input0:
                        buttons.numInputs += 1
                        player.input[buttons.numInputs - 1] = 0 # type: ignore
                    elif input1:
                        buttons.numInputs += 1
                        player.input[buttons.numInputs - 1] = 1 # type: ignore
                else:
                    if displayDialogueOption(buttons):
                        scenarioFile = buttons.dialogueOption[:2]
                        reader = DialogueReader("scenario dialogue/" + scenarioFile + ".dlg", scenarioNum)
                        state = 6
                        print("yay")

                if buttons.numInputs == buttons.maxInput:
                    buttons.calcOut(player.input[0], player.input[1])
                    buttons.numInputs = 0
        elif state == 6:
            reader.updateLine(keys[pygame.K_SPACE])
            # print("current text", reader.contentText)
            SCREEN.fill(BGCOLOUR)
            reader.drawWindow(SCREEN, SCREENWIDTH, SCREENHEIGHT, FONT)

            if reader.endDialogue:
                state = 0   
        #---------- PAUSE MENU ----------#
        elif state == 8:
            currentButtons = [reloadButton, quitButton]
            SCREEN.blit(PAUSEIMAGE, (0, 0))
            if keys[pygame.K_ESCAPE]:
                state = 5

            displayButtons(currentButtons)
            if reloadButton.pressed():
                # have function that does all the cellular stuff and player + buttons positions
                state = 2    
            elif quitButton.pressed():
                state = 0 
        pygame.display.update()
        
    # break loop and exit program
    pygame.quit()

# only occurs when file is run directly
if __name__ == "__main__":
    main()
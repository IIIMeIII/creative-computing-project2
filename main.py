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
pygame.display.set_caption("Make the Right(?) Choice")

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
button0 = Button(SCREENWIDTH / 2 - 248, SCREENHEIGHT / 2 + 10, 0)
button1 = Button(SCREENWIDTH / 2 + 12, SCREENHEIGHT / 2 + 10, 1)
confirmButton = Button(SCREENWIDTH / 2 - 120, SCREENHEIGHT / 2 + 70, None, pygame.image.load("images/buttons/next_button.png"))

#---------- IN GAME BUTTONS ----------#
scene1Options = ["o1be honest, I don't know where this is", 
                "o2lie and pretend I've heard of this place", 
                "o3acknowledge and change the topic"]
    
scene2Options = ["o4I need to get to a shop and tell someone I'm not safe", 
                "o5I need to trick him into thinking I live somewhere else", 
                "o6Make it obvious that I don't want to talk anymore, maybe he will go away",
                "o7Maybe I could get to a friend's house", 
                "o8I need to lose this guy quick! Can I get away from him fast enough?"]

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
    
    drawTxt(text = "solve for " + str(logicButton.numToSolveFor), 
            textColour = (0, 0, 0), font = FONT, 
            xPos = SCREENWIDTH/2 - 90,  yPos = SCREENHEIGHT/2 - 70)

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

def initaliseLogicButtonArray(possiblePositions, sceneOptions, numSceneOptions):
    allButtonTypes = [NotButton, NorButton, NandButton, AndButton, OrButton]
    allButtonPositions = findButtonPos(possiblePositions, numSceneOptions)
    tempButtonList = []

    for col, row in allButtonPositions:  
        buttonType = random.choice(allButtonTypes)
        button = buttonType(col * TILESIZE, row * TILESIZE)
        tempButtonList.append(button)

    for i in range(numSceneOptions):
        tempButtonList[i].dialogueOption = sceneOptions[i]
        print(tempButtonList[i].dialogueOption)

    return tempButtonList

#---------- MAIN LOOP ----------#
def main():
    #---------- CELLULAR AUTOMATON ----------#
    cellularAutomaton = cag(BASEWIDTH, BASEHEIGHT, 60, 15)
    noiseMap = cellularAutomaton.genNoiseArray()
    cellularMap = cellularAutomaton.applyCellularAutomata(noiseMap)

    #---------- GAME SETUP ----------#
    allPlayerPositions = playerStartPositions(cellularMap)
    playerPos = random.choice(allPlayerPositions)
    allButtons = []

    #---------- VARIABLES ----------#
    running = True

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
                state = 1 # go to how to play screen
            elif controlsButton.pressed():
                state = 2 # go to controls screen
            elif playButton.pressed():
                state = 3 # go to scene picker screen
        
        #---------- HOW TO PLAY MENU ----------#
        elif state == 1:
            currentButtons = [backButton, nextButton]
            SCREEN.blit(HTPIMAGES[HTPmenuIndex], (0, 0))
            # go back to main menu
            if keys[pygame.K_ESCAPE]:
                state = 0
                
            displayButtons(currentButtons)
            # cycle through images
            if backButton.pressed() and HTPmenuIndex != 0:
                HTPmenuIndex -= 1
            elif nextButton.pressed() and HTPmenuIndex < len(HTPIMAGES) - 1:                                      
                HTPmenuIndex += 1
        
        #---------- CONTROLS MENU ----------#
        elif state == 2:
            SCREEN.blit(CONTROLSIMAGE, (0, 0))
            drawTxt(text = "if you cannot leave a space",
                    textColour = (255, 0, 0), font = FONT,
                    xPos = SCREENWIDTH / 2 - 55, yPos = SCREENHEIGHT / 2 - 50)
            drawTxt(text="or any button is unaccessible,",
                    textColour = (255, 0, 0), font = FONT,
                    xPos = SCREENWIDTH / 2 - 55, yPos = SCREENHEIGHT / 2 - 20)
            drawTxt(text = "go to the pause menu and",
                    textColour = (255, 0, 0), font = FONT,
                    xPos = SCREENWIDTH / 2 - 55, yPos = SCREENHEIGHT / 2 + 10)
            drawTxt(text="press the reload button",
                    textColour = (255, 0, 0), font = FONT,
                    xPos = SCREENWIDTH / 2 - 55, yPos = SCREENHEIGHT / 2 + 40)
            # go back to main menu
            if keys[pygame.K_ESCAPE]:
                HTPmenuIndex = 0
                state = 0
        
        #---------- SCENE PICKER MENU ----------#
        elif state == 3:
            currentButtons = [scene1Button, scene2Button]
            SCREEN.blit(BLANKMENU, (0, 0))
            # go back to main menu
            if keys[pygame.K_ESCAPE]:
                state = 0
            displayButtons(currentButtons)

            # empty the button array if it is still populated
            if allButtons:
                print("still has buttons")
                allButtons.clear()
                
            # set scenario file and number based on the button pressed
            # number of dialogue options is set based on the 
            # amount of options the scene has
            # initialise dialogue reader with these values
            # initialise the button array 
            # start the scenario
            if scene1Button.pressed():
                scenarioFile = "scenario dialogue/scene1.dlg"
                scenarioNum = 1
                numDialogueOptions = len(scene1Options)
                reader = DialogueReader(scenarioFile, scenarioNum)
                allButtons = initaliseLogicButtonArray(allPlayerPositions, scene1Options, len(scene1Options))
                player = Player(playerPos[0] * TILESIZE, playerPos[1] * TILESIZE, scenarioNum)
                state = 4
            if scene2Button.pressed():
                scenarioFile = "scenario dialogue/scene2.dlg"
                scenarioNum = 2
                numDialogueOptions = len(scene2Options)
                reader = DialogueReader(scenarioFile, scenarioNum)
                allButtons = initaliseLogicButtonArray(allPlayerPositions, scene2Options, len(scene2Options))
                player = Player(playerPos[0] * TILESIZE, playerPos[1] * TILESIZE, scenarioNum)
                state = 4

        #---------- PRE MAIN GAME ----------#
        elif state == 4:
            SCREEN.fill(BGCOLOUR)
            # draw reader window
            reader.drawWindow(SCREEN, SCREENWIDTH, SCREENHEIGHT, FONT, scenarioNum)
            # press space to skip through dialogue
            reader.updateLine(keys[pygame.K_SPACE])

            if reader.endDialogue:
                state = 5
        
        #---------- MAIN GAME ----------#
        elif state == 5:
            # pause game
            if keys[pygame.K_p]:
                state = 8
            # draw cellular automaton grid
            cellularAutomaton.drawGrid(SCREEN, cellularMap, TILESIZE)
            # draw buttons
            displayButtons(allButtons)
            # draw player
            player.draw(SCREEN)
            # enable player movement
            player.movement(SCREENWIDTH, SCREENHEIGHT, cellularAutomaton.tiles, cellularMap)

            # collision with buttons
            for button in allButtons:
                if not (player.playerRect.colliderect(button.buttonRect)):
                    button.numInputs = 0
                    continue # skip button player is not colliding with
                # only display input surface if button has not caluated an output
                # from the player's inputs
                if button.numInputs != button.maxInput and not button.calculated:
                    input0, input1 = inputSurface(button, button0, button1)
                    # increase the button's amount of current inputs
                    # assign the input  at the correct index
                    if input0:
                        button.numInputs += 1
                        player.input[button.numInputs - 1] = 0
                    elif input1:
                        button.numInputs += 1
                        player.input[button.numInputs - 1] = 1
                else:
                    # show the dialogue text attached to the button
                    if displayDialogueOption(button) and button.outputResult == button.numToSolveFor:
                        # re-initialise the reader with a new file and change the state
                        scenarioFile = button.dialogueOption[:2] # take characters before 2nd index [0, 1]
                        reader = DialogueReader("scenario dialogue/" + scenarioFile + ".dlg", scenarioNum)
                        state = 6
                        
                    # remove the button from the array if they did not solve for the correct output
                    if button.outputResult != button.numToSolveFor:
                        allButtons.remove(button)

                # calculate an output once the buttons amount of inputs = its max inputs
                # reset its number of inputs       
                if button.numInputs == button.maxInput:
                    button.calcOut(player.input[0], player.input[1])
                    button.numInputs = 0
            # game ends if the button array is empty
            if not allButtons:
                state = 7
        
        #---------- POST MAIN GAME ----------#
        elif state == 6:
            SCREEN.fill(BGCOLOUR)
            # draw reader window
            reader.drawWindow(SCREEN, SCREENWIDTH, SCREENHEIGHT, FONT)
            # press space to skip through dialogue
            reader.updateLine(keys[pygame.K_SPACE])

            # once dialogue is over give the player the option to go back to
            # the main menu
            if reader.endDialogue:
                SCREEN.blit(PAUSEIMAGE, (0, 0))
                quitButton.draw(SCREEN)
                drawTxt(text = "You finished the scenario!", 
                    textColour = (0, 0, 0), font = FONT, 
                    xPos = SCREENWIDTH/2 - 170,  yPos = SCREENHEIGHT/2 - 120)
                drawTxt(text = "Do you think you made the right choice?", 
                    textColour = (0, 0, 0), font = FONT, 
                    xPos = SCREENWIDTH/2 - 200,  yPos = SCREENHEIGHT/2 - 90)
                
                if quitButton.pressed():
                    state = 0

        #---------- GAME OVER ----------#
        elif state == 7:
            SCREEN.blit(PAUSEIMAGE, (0, 0))
            quitButton.draw(SCREEN)
            
            drawTxt(text = "Uh oh! You couldn't think of anything to say :(", 
                    textColour = (0, 0, 0), font = FONT, 
                    xPos = SCREENWIDTH/2 - 200,  yPos = SCREENHEIGHT/2 - 120)

            if quitButton.pressed():
                state = 0
        
        #---------- PAUSE MENU ----------#
        elif state == 8:
            currentButtons = [reloadButton, quitButton]
            SCREEN.blit(PAUSEIMAGE, (0, 0))
            if keys[pygame.K_ESCAPE]:
                state = 5

            displayButtons(currentButtons)
            if reloadButton.pressed():
                noiseMap = cellularAutomaton.genNoiseArray()
                cellularMap = cellularAutomaton.applyCellularAutomata(noiseMap)
                state = 5    
            elif quitButton.pressed():
                state = 0 
        
        pygame.display.update()
        
    # break loop and exit program
    pygame.quit()

# only occurs when file is run directly
if __name__ == "__main__":
    main()
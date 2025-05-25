import pygame

class DialogueReader:
    def __init__(self, dialogueFile, sceneNum):
        self.dialogueFile = self.getDialogueFromFile(dialogueFile)
        self.sceneNum = sceneNum
        self.speakerName = ""
        self.contentText = ""
        self.currentLine = -1
        self.dialogueBoxHeight = 300

        self.goToNextLine()
        self.goNext = False
        self.endDialogue = False
    
    def getDialogueFromFile(self, dialogueFile):
        file = open(dialogueFile)
        fileData = file.read()
        file.close()
        lines = fileData.split('\n')
        # print(lines)
        return lines

    def goToNextLine(self):
        self.currentLine += 1
        if self.currentLine >= len(self.dialogueFile):
            print("dialogue over")
            self.endDialogue = True
            return
        line = self.dialogueFile[self.currentLine]
        if line[0] == '~':
            self.playerSpeak(line)
        elif line[0] == '%':
            self.narration(line)
        else:
            # print("npc speak")
            self.npcSpeak(line)

    def playerSpeak(self, playerLine):
        self.speakerName = "You" 
        self.contentText = playerLine[1:] 

    def npcSpeak(self, npcLine):
        if self.sceneNum == 1:
            self.speakerName = "Gym Bro"
        else:
            self.speakerName = "Suspicious Individual"

        self.contentText = npcLine

    def narration(self, narratorLine):
        self.speakerName = ""
        self.contentText = narratorLine[1:]

    def updateLine(self, nextKey):
        if nextKey and self.goNext == False:
            self.goNext = True  
            self.goToNextLine()
        
        if not nextKey:
            self.goNext = False

    def drawWindow(self, surface, width, height, font, sceneNum):
        currentSpeaker = font.render(self.speakerName, True, (0, 0, 0))
        currentContent = font.render(self.contentText, True, (0, 0, 0))
        continueTxt = font.render("press SPACE to continue", True, (0, 0, 0))
        
        pygame.draw.rect(surface, (0, 0, 0), 
                         (0, height - self.dialogueBoxHeight, width, self.dialogueBoxHeight))
        pygame.draw.rect(surface, (255, 255, 255), 
                         (10, height - self.dialogueBoxHeight + 10, width - 20, self.dialogueBoxHeight - 20))
        
        surface.blit(currentSpeaker, (20, height - self.dialogueBoxHeight + 15))
        surface.blit(currentContent, (20, height - self.dialogueBoxHeight + 50))
        surface.blit(continueTxt, (width - 350, height - 50))

        # load and resize player & npc images
        # display them
        if sceneNum == 1:
            playerImage = pygame.image.load("images/sprites/scene1_player.png")
            npcImage = pygame.image.load("images/sprites/scene1_npc.png")
            
            scaledPlyrImage = pygame.transform.scale(playerImage, (200, 200))
            scaledNpcImage = pygame.transform.scale(npcImage, (200, 200))
            
            surface.blit(scaledPlyrImage, (width / 2 - 300, height - self.dialogueBoxHeight - 300))
            surface.blit(scaledNpcImage, (width / 2 + 100, height - self.dialogueBoxHeight - 300))
        elif sceneNum == 2:
            playerImage = pygame.image.load("images/sprites/scene2_player.png")
            npcImage = pygame.image.load("images/sprites/scene2_npc.png")
            
            scaledPlyrImage = pygame.transform.scale(playerImage, (200, 200))
            scaledNpcImage = pygame.transform.scale(npcImage, (200, 200))
            
            surface.blit(scaledPlyrImage, (width / 2 + 200, height - self.dialogueBoxHeight - 300))
            surface.blit(scaledNpcImage, (width / 2 - 100, height - self.dialogueBoxHeight - 300))
import pygame

class Player:
    def __init__(self, xPos, yPos, scene):
        playerGraphics = None

        if scene == 1:
            playerGraphics = pygame.image.load('images/sprites/scene1_player.png')
        elif scene == 2:
            playerGraphics = pygame.image.load('images/sprites/scene2_player.png')

        self.image = playerGraphics
        self.xPos = xPos
        self.yPos = yPos
        self.playerRect = pygame.Rect(self.xPos, self.yPos, self.image.get_width(), self.image.get_height()) # type: ignore
        self.input = [None, None]
        self.speed = 5

    def movement(self, maxWidth, maxHeight, tileArray, mapArray):
        keys = pygame.key.get_pressed()
        # up
        if keys[pygame.K_w] and self.canPlayerMove(0, -self.speed, maxWidth, maxHeight, tileArray, mapArray):
            self.playerRect.y -= self.speed
        # left
        if keys[pygame.K_a] and self.canPlayerMove(-self.speed, 0, maxWidth, maxHeight, tileArray, mapArray):
            self.playerRect.x -= self.speed
        # down
        if keys[pygame.K_s] and self.canPlayerMove(0, self.speed, maxWidth, maxHeight, tileArray, mapArray):
            self.playerRect.y += self.speed
        # right
        if keys[pygame.K_d] and self.canPlayerMove(self.speed, 0, maxWidth, maxHeight, tileArray, mapArray):
            self.playerRect.x += self.speed

    def canPlayerMove(self, newX, newY, maxWidth, maxHeight, tileArray, mapArray):
        newRect = self.playerRect.move(newX, newY)
        # check if player is within map bounds
        if (newRect.x <= 0 or newRect.x >= maxWidth) or (newRect.y <= 0 or newRect.y >= maxHeight):
            return False
        
        for row in range(mapArray.shape[0]):
            for col in range(mapArray.shape[1]):
                if mapArray[row, col] == 1:  # It's a wall
                    if newRect.colliderect(tileArray[row][col]):
                        return False  # Blocked by a wall
                    
        return True  # No wall collision
    
    def draw(self, screen):
        screen.blit(self.image, (self.playerRect.x, self.playerRect.y))
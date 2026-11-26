import random

class Board:

#0 = dry
#1 = slime
    def __init__(self, pos1, pos2, tiles):
        self.pos1 = pos1
        self.pos2 = pos2
        self.tiles = tiles

    def changeTiles(self):
        tiles = self.tiles
        player1 = self.pos1
        player2 = self.pos2
        newTiles = []
        for i,tile in enumerate(tiles):
            #The tiles where players are are not changed
            if i == player1 or i == player2:
                newTiles.append(tile)
            else:
                #The others have a 50% of chance of changing
                n = random.random()
                if n < 0.5:
                    newTiles.append(tile)
                else:
                    if tile == 1:
                        newTiles.append(0)
                    else:
                        newTiles.append(1)
        self.tiles = newTiles

    def movePlayer1(self, input):
        #We move the player if the input is not 0
        if input != 0:
            actualPosition = self.pos1
            newPosition = self.jump(actualPosition, input)
            self.pos1 = newPosition

    def movePlayer2(self, input):
        #We move the player if the input is not 0
        if input != 0:
            actualPosition = self.pos2
            newPosition = self.jump(actualPosition, input)
            self.pos2 = newPosition
        
    
    def jump(self, position, input):
        tiles = self.tiles
        newPosition = position + input
        finish = tiles[len(tiles)-1]
        if newPosition < len(tiles):
            #For making a jump of 1 or 2 tiles we have different values os falling, being greater if the tile is slimmy
            if input == 1:
                if tiles[newPosition] == 0:
                    if random.random() < 0.1:
                        newPosition = 0
                elif tiles[newPosition] == 1:
                    if random.random() < 0.4:
                        newPosition = 0
            elif input == 2:
                if tiles[newPosition] == 0:
                    if random.random() < 0.3:
                        newPosition = 0
                elif tiles[newPosition] == 1:
                    if random.random() < 0.7:
                        newPosition = 0
        else:
            #If we make a jump greater than the distance we have to the last tile, we end up automatically in the last tile
            newPosition = len(tiles) -1
            #We also check the probabilities of falling when making a jump to the last tile
            if input == 1:
                if finish == 0:
                    if random.random() < 0.1:
                        newPosition = 0
                elif finish == 1:
                    if random.random() < 0.4:
                        newPosition = 0
            elif input == 2:
                if finish == 0:
                    if random.random() < 0.3:
                        newPosition = 0
                elif finish == 1:
                    if random.random() < 0.7:
                        newPosition = 0
        return newPosition

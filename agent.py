import copy
import json
import random

class Agent:

    statesValue = None
    states = None
    learningRate = 0.2
    discountRate = 0.9
    epsilon = None

    def __init__(self, game):
        self.game = game
        self.statesValue = dict()
        self.states = []
        mode = self.game.version
        if mode == "Train AI":
            self.epsilon = 0.3
        else:
            self.epsilon = 0

    def chooseAction(self, jumps):
        #This will only happen if the random number between [0,1] is strictly negative than the epsilon defined before.
        #So if the mode is not Train AI, this option will never happen
        if random.random() < self.epsilon:
            return random.choice(jumps)
        valueMax = -999
        for j in jumps:
            #Simulate the next move by choosing the possible jumps
            currentBoard = copy.deepcopy(self.game.board)
            currentBoard.movePlayer2(j)
            tiles = currentBoard.tiles
            position = currentBoard.pos2
            #We are only interested in the next two tiles, not the whole board
            nextTiles = tiles[position+1:position+3]
            #Store in a tuple the position of player1, 2 and the next tiles of the AI.
            nextBoard = (currentBoard.pos1, currentBoard.pos2, tuple(nextTiles))
            #If the key is not yet in the dict, we assign it a value of 0
            if (self.statesValue.get(nextBoard) is None):
                value = 0
            else:
                value = self.statesValue.get(nextBoard)
            
            #Check if the value is greater than the already stored
            if value > valueMax:
                actions = [j]
                valueMax = value
            #if it's equal, store the value in a list
            if value == valueMax:
                actions.append(j)
        #Choose one action regarding the actions with the same value
        return random.choice(actions)
    
    def turnAI(self):
        possibleJumps = [0, 1, 2]
        jump = self.chooseAction(possibleJumps)
        #Now make the real jump after checking all the possible next scenarios and choosing the best one.
        self.game.board.movePlayer2(jump)
        board = self.game.board
        tiles = board.tiles
        position = board.pos2
        nextTiles = tiles[position+1:position+3]
        nextBoard = (board.pos1, board.pos2, tuple(nextTiles))
        self.states.append(nextBoard)
        return board.pos2
    
    def load(self, difficulty, nGames=None):
        #We load the file regarding the different difficulties
        if difficulty == "Easy":
            n = 100
        elif difficulty == "Medium":
            n = 1000
        elif difficulty == "Hard":
            n = 50000
        else:
            n = nGames
        try:
            with open(f"trainings/training_{n}_games.json", "r") as file: 
                str_d = json.load(file)
            #Need to convert the dict from the Strings to the tuple again
            self.statesValue = {eval(k):v for k,v in str_d.items()}
        except:
            raise FileNotFoundError(f"No file with an AI trained by playing {n} games. Please, train it first")


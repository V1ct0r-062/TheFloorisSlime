import random

class Dummy:

    def __init__(self, game, strategy):
        self.game = game
        self.strategy = strategy
    
    def turnDummy(self):
        #The dummy just plays by choosing a random value between the possible jumps
        possibleJumps = [0, 1, 2]
        strategy = self.strategy
        if strategy == "Safe":
            jump = 1
        elif strategy == "Normal":
            jump = random.choice(possibleJumps)
        else:
            jump = 2
        newPosition = self.game.board.pos1 + jump
        self.game.board.movePlayer1(jump)
        position1 = self.game.board.pos1
        return position1
    

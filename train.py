from dummy import Dummy
from agent import Agent
import json
import random
from board import Board

class Train:
    def __init__(self, game, nGames):
        self.game = game
        self.nGames = nGames

    def playTurn(self):
        strategy = input("Choose a dummy strategy (Safe, Normal, Risky): ")
        while strategy != "Safe" and strategy != "Normal" and strategy != "Risky":
            strategy = input("Choose a dummy strategy (Safe, Normal, Risky): ")
        dummy = Dummy(self.game, strategy)
        agent = Agent(self.game)
        tWins = 0
        #Simulate a game between the dummy and the AI to train it
        tLoses = 0
        for _ in range(self.nGames):
            n = random.random() #Randomly choosing which player starts, so player1 do not always starts
            positionPlayer1 = self.game.board.pos1
            positionPlayer2 = self.game.board.pos2
            tiles = self.game.board.tiles
            finish = len(tiles) -1
            while positionPlayer1 != finish and positionPlayer2 != finish:
                if n < 0.5:
                #first the player1 plays
                    positionPlayer1 = dummy.turnDummy()
                    if positionPlayer1 == finish:
                        break
                    positionPlayer2 = agent.turnAI()
                else:
                    positionPlayer2 = agent.turnAI()
                    if positionPlayer2 == finish:
                        break
                    positionPlayer1 = dummy.turnDummy()
                self.game.board.changeTiles()
            #Update the dict at the end of each match
            wins, loses = self.feedReward(agent, positionPlayer1, positionPlayer2, finish)
            #Reset a the game at the end of each match
            tWins += wins
            tLoses += loses
            self.resetGame()
        self.save(agent.statesValue, tWins, tLoses)
    
    def feedReward(self, agent, pos1, pos2, finish):
        lr = agent.learningRate
        discountRate = agent.discountRate
        states = agent.states
        d = agent.statesValue
        wins = 0
        loses = 0
        #If the AI has won, start with a reward of 1 or -1 if lost
        if pos1 == finish:
            loses +=1
            reward = -1
        elif pos2 == finish:
            wins +=1
            reward = 1
        else:
            reward = 0
        vNext = 0
        #Go backwards in the number of states that the AI
        for s in reversed(states):
            #Initialise the value of the state if it wasn't there before
            if d.get(s) is None:
                d[s] = 0
            #Update the value regarding the value function chosen
            d[s] += lr * (reward +  (discountRate*vNext) - d[s])
            reward = 0
            vNext = d[s]
        #Empty the states list for a new match
        agent.states = []
        return wins, loses

    def save(self, d, wins, loses):
        #Save the dict to a file, but as it cannot read tuples, we need first to convert it
        str_d = {str(k):v for k,v in d.items()}
        with open(f"trainings/training_{self.nGames}_games.json", "w") as file: 
            json.dump(str_d, file, indent=4)
        print("Training finished!")
        print(f"The agent has won: {wins} games")
        print(f"The dummy has won: {loses} games")

    def resetGame(self):
        posibleValues = [0, 1]
        tiles = [random.choice(posibleValues) for _ in range(0,10)]
        b = Board(0,0,tiles)
        self.game.board = b
from board import Board
from agent import Agent
from train import Train
import random
import time
import os

class Game:

    winner = None

    def __init__(self, board, mode, version=None):
        self.board = board
        self.version = version
        self.mode = mode

    def initialiseGame(self):
        posibleValues = [0, 1]
        tiles = [random.choice(posibleValues) for _ in range(0,10)]
        board = Board(0, 0, tiles)
        self.board = board
        agent = Agent(self)
        if self.mode == "Play":
            difficulty = None
            nGames = None
            if self.version == "vs AI":
                #For playing vs the AI, we choose different difficulties, which depends on the number of games
                #the AI has played for training
                difficulty = input("Please choose a difficulty (Easy, Medium, Hard, Custom): ")
                while difficulty != "Easy" and difficulty != "Medium" and difficulty != "Hard" and difficulty != "Custom":
                    difficulty = input("Please choose a difficulty (Easy, Medium, Hard, Custom): ")
                if difficulty == "Custom":
                    #if this is chosen, first the AI will be trained
                    print("The AI will first be trained")
                    nGames = int(input("How many games you want your AI to have been trained with?\n"))
                    train = Train(self, nGames)
                    train.playTurn()
                agent.load(difficulty, nGames)
            self.playTurn(difficulty, nGames, agent)
        elif self.mode == "Train AI":
            nGames = int(input("Please indicate with how many matches you want to train the AI with: "))
            train = Train(self, nGames)
            train.playTurn()

    def playTurn(self, difficulty=None, nGames=None, agent=None):
        positionPlayer1 = self.board.pos1
        positionPlayer2 = self.board.pos2
        tiles = self.board.tiles
        finish = len(tiles) -1
        n = random.random() #Randomly choosing which player starts, so player1 do not always starts
        if n < 0.5:
            print("PLAYER1 starts")
            time.sleep(5)
        else:
            print("PLAYER2 starts")
            time.sleep(5)
        print(f"The starting board is like this:\n{tiles}" + 
              "\nWhere 0 means a dry tile and 1 means a slimy tile") #Showing the board to the players
        #Keep playing until one has reached the finish line
        while positionPlayer1 != finish and positionPlayer2 != finish:
            if n < 0.5:
                #first the player1 plays
                positionPlayer1, positionPlayer2 = self.firstPlayer1(positionPlayer1, positionPlayer2, tiles, agent)
            else:
                #first the player2 plays
                positionPlayer1, positionPlayer2 = self.firstPlayer2(positionPlayer1, positionPlayer2, tiles, agent)
            #Mutate the tiles and show the new board
            self.board.changeTiles()
            tiles = self.board.tiles
            indeces = [x for x in range(1, len(tiles)+1)]
            print(f"The new board is: \n{indeces} \n{tiles}" + "\nRemenber, 0 means a dry tile and 1 means a slimy tile")
        #Declare the winner and print it
        if positionPlayer1 == finish:
            self.winner = "Player1"
        else:
            self.winner = "Player2"
        if difficulty == "Custom":
            os.remove(f"trainings/training_{nGames}_games.json")
        print(f"Winner: {self.winner}")

    def firstPlayer1(self, positionPlayer1, positionPlayer2, tiles, agent):
        print("Player1 turn" +"-"*50)
        indeces = [x for x in range(1, len(tiles)+1)]
        print(f"Board: \n{indeces} \n{tiles}")
        print("You are in tile ", positionPlayer1 +1)
        print("Player2 is in tile ", positionPlayer2 +1)
        positionPlayer1 = self.turnPlayer1()
        #if player1 already reach the finish line, player2 doesn't play
        if positionPlayer1 == len(tiles) - 1:
            return positionPlayer1, positionPlayer2
        #for the Multiplayer version, we make a real person play just as we did with the player1
        if (self.version == "Multiplayer"):
            print("Player2 turn" +"-"*50)
            indeces = [x for x in range(1, len(tiles)+1)]
            print(f"Board: \n{indeces} \n{tiles}")
            print("Player1 is in tile ", positionPlayer1 +1)
            print("You are in tile ", positionPlayer2 +1)
            positionPlayer2 = self.turnPlayer2()
        elif (self.version == "vs AI"):
            #Otherwise, just the AI plays without printing anything in the terminal
            positionPlayer2 = agent.turnAI()
        return positionPlayer1, positionPlayer2
    
    def firstPlayer2(self, positionPlayer1, positionPlayer2, tiles, agent):
        #Do the same as before, but the other way around
        if (self.version == "Multiplayer"):
            print("Player2 turn" +"-"*50)
            indeces = [x for x in range(1, len(tiles)+1)]
            print(f"Board: \n{indeces} \n{tiles}")
            print("Player1 is in tile ", positionPlayer1 +1)
            print("You are in tile ", positionPlayer2 +1)
            positionPlayer2 = self.turnPlayer2()
        elif (self.version == "vs AI"):
            positionPlayer2 = agent.turnAI()
        if positionPlayer2 == len(tiles) - 1:
                return positionPlayer1, positionPlayer2
        print("Player1 turn" +"-"*50)
        indeces = [x for x in range(1, len(tiles)+1)]
        print(f"Board: \n{indeces} \n{tiles}")
        print("You are in tile ", positionPlayer1 +1)
        print("Player2 is in tile ", positionPlayer2 +1)
        positionPlayer1 = self.turnPlayer1()
        return positionPlayer1, positionPlayer2

    def turnPlayer1(self):
        #Choose the jump
        jump = int(input("Player1, choose a value among 0, 1 or 2:" \
        "\n0 if you don't want to move" \
        ", 1 if you want to jump 1 tile" \
        ", 2 if you want to jump 2 tiles\n"))
        while jump != 0 and jump != 1 and jump != 2:
            jump = int(input("Please choose a value among 0, 1 or 2:" \
            "\n0 if you don't want to move" \
            ", 1 if you want to jump 1 tile" \
            ", 2 if you want to jump 2 tiles\n"))
        newPosition = self.board.pos1 + jump
        self.board.movePlayer1(jump)
        return self.board.pos1
    
    def turnPlayer2(self):
        #Choose the jump
        jump = int(input("Player2, choose a value among 0, 1 or 2:" \
        "\n0 if you don't want to move" \
        ", 1 if you want to jump 1 tile" \
        ", 2 if you want to jump 2 tiles\n"))
        while jump != 0 and jump != 1 and jump != 2:
            jump = int(input("Please choose a value among 0, 1 or 2:" \
            "\n0 if you don't want to move" \
            ", 1 if you want to jump 1 tile" \
            ", 2 if you want to jump 2 tiles\n"))
        self.board.movePlayer2(jump)
        return self.board.pos2
        
    
from game import Game
from board import Board
import random
import time

def main():
    print("WELCOME to The Floor is Slime")
    print("Do you wanna play or train the AI?")
    time.sleep(3)
    #Here we decide whether we want to play a game or just Train the AI
    mode = input("Play or Train AI: ")
    while mode != "Play" and mode != "Train AI":
        mode = input("Play or Train AI: ")
    if mode == "Play":
        #If we want to play, we have to decide if we want to play against another real player or vs the trained AI
        print("Please select the version you want to play: ")
        version = input("Multiplayer or vs AI: ")
        while version != "Multiplayer" and version != "vs AI":
            version = input("Multiplayer or vs AI: ")
        posibleValues = [0, 1]
        tiles = [random.choice(posibleValues) for _ in range(0,10)]
        b = Board(0,0,tiles)
        g = Game(b, mode, version)
        g.initialiseGame()
    if mode == "Train AI":
        posibleValues = [0, 1]
        tiles = [random.choice(posibleValues) for _ in range(0,10)]
        b = Board(0,0,tiles)
        g = Game(b, mode)
        g.initialiseGame()

if __name__ == "__main__":
    main()
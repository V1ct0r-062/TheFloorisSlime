Welcome to "The Floor is Slime"!

In this game, you will have to reach the finish line after jumping a selected number of tiles. But, be careful! You can fall off, which will make you go to the starting position again

There is a total number of 10 tiles, where you start in the first one and have to reach the last one by making jumps of one or two tiles. In addition to that, you can also don't make any move in your turn if you feel like you are gonna fall in the next jump.

There are two types of tiles, dry and slimy, marked as 0 and 1 in the game, respectively. The slimy ones have a greater probability of making you fall when you jump to one of them. Apart from that, making a double jump has greater probability of falling that just a single jump.

To start the game, you just have to run the main.py archive, and you will play it through the terminal.
First, it will ask you if you want to Play or train the AI. Training the AI will asks you to choose a number of games you want to train the AI with, and it will just play against the dummy, which can have different strategies: Safe, making only one jump; Risky, jumping 2 tiles or Normal, which chooses a random jump between all the possible actions (0, 1 or 2).

For the Play menu, you can choose if you want to play against a mate (Multiplayer) or if you want to play against the trained AI.
For the Multiplayer mode, the two people play in the same computer. The board will be shown with the dry and slimy tiles for both players. In each turn, the corresponding player has to choose if he doesn't make a jump, jump 1 tile, or jump 2 tiles, making a decision that could depend on the state of the board, the position of the other player and his position.
For playing against the AI, you have to choose the difficulty of the game (for each difficulty the AI has been trained with: Easy = 100 games, Medium = 1000 games, Hard = 50000), which will automatically load a file to its memory. If you want a personalized experience, you can choose the Custom difficulty and the AI will first be trained against the dummy with the number of games you chose. After any of those two options, a game will be played where you are Player1 and have to make the same decisions as in for the Multiplayer mode.
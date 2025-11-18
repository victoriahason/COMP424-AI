# COMP30024 Artificial Intelligence, Semester 1 2024
# Project Part B: Game Playing Agent

from referee.game import PlayerColor, Action, PlaceAction, Coord, Direction
import copy
from .noderandom import Node
import random

def render(board, use_color: bool=False, use_unicode: bool=False) -> str:
        """
        Returns a visualisation of the game board as a multiline string, with
        optional ANSI color codes and Unicode characters (if applicable).
        """
        def apply_ansi(str, bold=True, color=None):
            bold_code = "\033[1m" if bold else ""
            color_code = ""
            if color == "r":
                color_code = "\033[31m"
            if color == "b":
                color_code = "\033[34m"
            return f"{bold_code}{color_code}{str}\033[0m"

        output = ""
        for r in range(11):
            for c in range(11):
                if (Coord(r, c)) in board:
                    color = board[Coord(r, c)]
                    color = "r" if color == PlayerColor.RED else "b"
                    text = f"{color}"
                    if use_color:
                        output += apply_ansi(text, color=color, bold=False)
                    else:
                        output += text
                else:
                    output += "."
                output += " "
            output += "\n"
        return output



class Agent:
    
    def check_and_clear(self, board):
        full_rows = set()
        full_cols = set()
    
        for r in range(11):
            if all(Coord(r, c) in board for c in range(11)):
                full_rows.add(r)
    
        for c in range(11):
            if all(Coord(r, c) in board for r in range(11)):
                full_cols.add(c)
    
        for row in full_rows:
            #print("full row is",row, "clearing now")
            for col in range(11):
                if Coord(row,col) in board:
                    del board[Coord(row, col)]
    
        for cs in full_cols:
            #print("full column is",cs, "clearing now")
            for rs in range(11):
                if Coord(rs,cs) in board:
                    del board[Coord(rs, cs)]




    def __init__(self, color: PlayerColor, **referee: dict):
        """
        This constructor method runs when the referee instantiates the agent.
        Any setup and/or precomputation should be done here.
        """
        self._color = color
        match color:
            case PlayerColor.RED:
                print("Testing: I am playing as RED")
            case PlayerColor.BLUE:
                print("Testing: I am playing as BLUE")
        self.state = {} #initialze the board to an empty dictionary
        self.player = PlayerColor.RED
        self.turns =1


    def action(self, **referee: dict) -> Action:

        #playing the first move?
        if(self.turns ==1 and self._color == PlayerColor.RED):
            return PlaceAction(Coord(4,5), Coord(4,6), Coord(5,4), Coord(5,5))
        if(self.turns ==2 and self._color == PlayerColor.BLUE):
            return PlaceAction(
                    Coord(2, 3), 
                    Coord(2, 4), 
                    Coord(2, 5), 
                    Coord(2, 6)
                )
        
        #every subsequent move
        currentstatenode= Node(None, self.state, None)
        c = currentstatenode.getchildren(self._color)
        #print("the number of possible place actions this random agent can chose from are:", len(c))
        #for x in c:
            #print (x.pa.coords)
        i = random.randint(0, (len(c)-1))
        return c[i].pa

        

    
    def update(self, color: PlayerColor, action: Action, **referee: dict):
        """
        This method is called by the referee after an agent has taken their
        turn. You should use it to update the agent's internal game state. 
        """


        
        # place the placeaction on the board dictionary
        place_action: PlaceAction = action
        c1, c2, c3, c4 = place_action.coords
        print(f"Testing: {color} played PLACE action: {c1}, {c2}, {c3}, {c4}")
        for coord in place_action.coords:
            self.state[coord] = color
        
        self.check_and_clear(self.state)

        #switch whos playing
        if self.player == PlayerColor.RED:
            self.player = PlayerColor.BLUE
        else:
            self.player = PlayerColor.RED
        
        ##add 1 to the number of turns
        self.turns = self.turns + 1


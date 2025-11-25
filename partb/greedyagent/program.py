# COMP30024 Artificial Intelligence, Semester 1 2024
# Project Part B: Game Playing Agent

from referee.game import PlayerColor, Action, PlaceAction, Coord, Direction
import copy
from .greedynode import Node
import time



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
            for col in range(11):
                if Coord(row,col) in board:
                    del board[Coord(row, col)]
    
        for cs in full_cols:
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
                self.othercolor= PlayerColor.BLUE
            case PlayerColor.BLUE:
                print("Testing: I am playing as BLUE")
                self.othercolor= PlayerColor.RED
        self.state = {} #initialze the board to an empty dictionary
        self.player = PlayerColor.RED
        self.turns =1


    def evala(self, node):
        mycolour = 0
        oponentcolour = 0
        for (coord, colour) in node._board.items():
            if colour == self._color:
                mycolour = mycolour+1
            else:
                oponentcolour = oponentcolour+1
        return mycolour - oponentcolour

    
    def evalb(self, node):
        row_dict = {}
        column_dict = {}
        for (coord, colour) in node._board.items():
            if colour == self._color: ###not sure if this works, make sure
                if(coord.r not in row_dict):
                    row_dict[coord.r] = 0
                else:
                    row_dict[coord.r] =row_dict[coord.r] + 1
                
                if(coord.c not in column_dict):
                    column_dict[coord.c] = 0
                else:
                    column_dict[coord.c] =column_dict[coord.c] + 1
        count1= 0
        for i in row_dict.values():
            if i >=7:
                count1+=1
        for k in column_dict.values():
            if k >=7:
                count1+=1
        #count1 will give us the number of rows/colums that are very filled with our peices = bad because then they can be easily cleared

        #print(mycolour - oponentcolour)
        return count1

    
    def eval(self, node):
        mycolour = 0
        oponentcolour =0
        row_dict = {}
        column_dict = {}
        for (coord, colour) in node._board.items():
            if colour == self._color: ###not sure if this works, make sure
                mycolour = mycolour+1
                
                if(coord.r not in row_dict):
                    row_dict[coord.r] = 0
                else:
                    row_dict[coord.r] =row_dict[coord.r] + 1
                
                if(coord.c not in column_dict):
                    column_dict[coord.c] = 0
                else:
                    column_dict[coord.c] =column_dict[coord.c] + 1
            else:
                oponentcolour = oponentcolour+1
        count1= 0
        for i in row_dict.values():
            if i >=7:
                count1+=1
        for k in column_dict.values():
            if k >=7:
                count1+=1
        #count1 will give us the number of rows/colums that are very filled with our peices = bad because then they can be easily cleared

        #print(mycolour - oponentcolour)
        return mycolour - oponentcolour - count1
    
    def getadjacentemptysquares(self, board):
        directions = [Direction.Up, Direction.Down, Direction.Left, Direction.Right]
        for coord, colour in board:
            if colour == self.player:
                for d in directions:
                    adjacentcoord = coord+d

    
    def minimax(self, node, depth, alpha, beta, maximizingPlayer):
        
        if (depth == 0 or (self.turns == 150)):
            return (None, self.eval(node)) 
        
        if maximizingPlayer:
            maxEval = float("-inf")
            bestmove = None
            
            children = node.getchildren(self._color)
            if (len(children)) == 0:
                print("no move possible")
                #return (None, self.eval(node))
                return (node, self.eval(node))
            
            for child in children:
                (lala, eval) = self.minimax(child, depth - 1, alpha, beta, False)
               
                if eval > maxEval:
                    maxEval = eval
                    bestmove = child 
			
                alpha = max(alpha, eval)
                if beta <= alpha:
                    #print("pruned a branch! yay")
                    break
            return (bestmove, maxEval)
            
        else:
            minEval = float("inf")
            bestmove = None
            
            children = node.getchildren(self.othercolor)
            if (len(children)) == 0:
                #return (None, self.eval(node))
                return (node, self.eval(node))

            for child in children:
                #_, eval = self.minimax(child, depth - 1, alpha, beta, True)
                (lalala, eval) = self.minimax(child, depth - 1, alpha, beta, True)
                #minEval = min(minEval, eval)
                if eval < minEval:
                    minEval = eval
                    bestmove = child
                
                beta = min(beta, eval)
                #print(beta)
                if beta <= alpha :
                    #print("pruned a branch! yay")
                    break
            return bestmove, minEval
    
    def greedy(self, node):
        i = (float("-inf"), None)
        children = node.getchildren(self._color)
        for child in children:
            x =(self.eval(child), child)
            if x[0]>i[0]:
                i = x
        return i[1].pa
    
    def is_full(self, board):
        return(len(board)>=80)
                
    
    def action(self, **referee: dict) -> Action:
        """
        This method is called by the referee each time it is the agent's turn
        to take an action. It must always return an action object. 
        """

        #playing the first move?
        if(self.turns ==1 and self._color == PlayerColor.RED):
            return PlaceAction(Coord(4,5), Coord(4,6), Coord(5,4), Coord(5,5))
        if(self.turns ==2 and self._color == PlayerColor.BLUE):
            return PlaceAction(Coord(2, 3), Coord(2, 4), Coord(2, 5), Coord(2, 6))
        
        #every subsequent later first greedy
        #once board is full enough, play with minimax

        currentstatenode= Node(None, self.state, None)

        #return self.greedy(currentstatenode)
        return self.greedy(currentstatenode)
    
    
    def update(self, color: PlayerColor, action: Action, **referee: dict):
        """
        This method is called by the referee after an agent has taken their
        turn. You should use it to update the agent's internal game state. 
        """
       
        
        place_action: PlaceAction = action
        c1, c2, c3, c4 = place_action.coords
        
        print(f"Testing: {color} played PLACE action: {c1}, {c2}, {c3}, {c4}")
        for coord in place_action.coords:
            self.state[coord] = color
        
        self.check_and_clear(self.state)
        
        if self.player == PlayerColor.RED:
            self.player = PlayerColor.BLUE
        else:
            self.player = PlayerColor.RED
        
        self.turns = self.turns + 1


from referee.game import PlayerColor, Action, PlaceAction, Coord, Direction #, PieceType, Piece
#from referee.game import Peice

import copy
import random
 
class Node:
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


    def __init__(self, pa, board, parent):
        self._board = copy.deepcopy(board)
        self.pa = pa
        self.parent = parent
        self.depth = 0
    
    def __eq__(self, other):
        return self._board == other._board

    def getchildren(self, personplaying):
        possibleplaceactions = self.get_successor_placeactions2(personplaying)
        successors = self.get_successor_states(possibleplaceactions, personplaying)
        return successors

    def get_adjacent_squares(self, board, personplaying):
        adjacentsquares = set()
        directions = [Direction.Up, Direction.Down, Direction.Left, Direction.Right]
        
        for coord,color in board.items():
            #print(coord,color)
            if color == personplaying:         
                for d1 in directions:
                    b1 = coord + d1
                    if b1 not in board:
                        adjacentsquares.add(b1)
        
        #print("here are the adjacent squares")
        #for x in adjacentsquares:
            #print(x)
        return adjacentsquares
    

    def get_successor_placeactions(self, personplaying):
        directions = [Direction.Up, Direction.Down, Direction.Left, Direction.Right]
        placeactions = set()

        ##maybe i should do for d2 in directions - d1???? just cause here i can have 2 of the same coordinates????
        ## of i can just remove any placeaction that contains 2 of the same coordinates
        
        for square in self.get_adjacent_squares(self._board, personplaying):
            for d2 in directions:
                b2 = square + d2
                if (b2 in self._board) or (b2 == square):
                    continue
                
                for d3 in directions:
                    b3 = b2 + d3
                    if (b3 in self._board) or (b3 == b2) or (b3 == square):
                        continue
                    
                    for d4 in directions:
                        b4 = b3 + d4
                        if (b4 in self._board) or (b4 == b3) or (b4 == b2) or (b4 == square):
                            continue
                        else:
                            possiblemove = PlaceAction(square, b2, b3, b4)
                            placeactions.add(possiblemove)
        


        pas = list(placeactions)
        return pas
    
    def get_successors(self,color):
        placeactions = set()
        for square in self.get_adjacent_squares(self._board, personplaying):
            for peice in PieceType(Enum):
                new = create_piece(peice, origin = coord)
                if all(c not in board for c in piece.coords):
                    place_action.add(new)
        
        pas = list(placeactions)
        return pas

    
    def get_successor_states(self, pa, color):
        states = []
        possiblemoves = pa
        for move in possiblemoves:
            newboard = copy.deepcopy(self._board)
            for block in move.coords:
                newboard[block] = color
            
            self.check_and_clear(newboard)
            newnode = Node(move, newboard, self)
            states.append(newnode)

        return states
    
    def get_successor_placeactions2(self, personplaying):
        directions = [Direction.Up, Direction.Down, Direction.Left, Direction.Right]
        placeactions = set()

        ##maybe i should do for d2 in directions - d1???? just cause here i can have 2 of the same coordinates????
        ## of i can just remove any placeaction that contains 2 of the same coordinates
        
        for square in self.get_adjacent_squares(self._board, personplaying):
            for d2 in directions:
                b2 = square + d2
                if (b2 in self._board) or (b2 == square):
                    continue
                
                for d3 in directions:
                    possible_starting_points = [square, b2]
                    for x in possible_starting_points:
                        b3 = x + d3
                        if (b3 in self._board) or (b3 == b2) or (b3 == square):
                            continue
                        
                        for d4 in directions:
                            possible_starting_points = [square, b2, b3]
                            for y in possible_starting_points:
                                b4 = b3 + d4
                                
                                if (b4 in self._board) or (b4 == b3) or (b4 == b2) or (b4 == square):
                                    continue
                                
                                else:
                                    possiblemove = PlaceAction(square, b2, b3, b4)
                                    placeactions.add(possiblemove)
    
        
        pas = list(placeactions)
        random.shuffle(pas)
        return pas


    
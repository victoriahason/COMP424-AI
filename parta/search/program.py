# COMP30024 Artificial Intelligence, Semester 1 2024
# Project Part A: Single Player Tetress
# python -m search < test-vis1.csv
# python -m search < test-vis2.csv


from .core import PlayerColor, Coord, PlaceAction, Direction
from .utils import render_board
from queue import PriorityQueue
from .node import Node

def heuristic(board, target):
    count1 = 0
    count2 = 0
     
    for coord,color in board.items():
        if coord.r == target.r:
            count1 = count1+1
        
        if coord.c == target.c:
            count2 = count2+1

    return (min((11-count1), (11-count2))/3)

def heur2(board, target):
    return min(abs((target.c)-(x.c)), abs((target.r)-(x.r)))

def traceback(state):
    solution = []
    while state.parent is not None:
        solution.append(state.pa)
        state = state.parent
    return solution[::-1]


def search(board, target) -> list:
   
    initialboard = board
    pq = PriorityQueue()
    initialstate = Node(initialboard, None, None)
    initialstate.update_g(0)
    pq.put((0, initialstate))
    
    while not pq.empty():
        beststate = pq.get()[1]

        if beststate.goaltest(target):
            sol = traceback(beststate)
            return sol
            
        
        pa = beststate.get_successor_placeactions()
        successors = beststate.get_successor_states(pa, target)
   

        for successor in successors:
            newgscore = beststate.g + 1
            if (newgscore < successor.g):
                successor.g = newgscore
                h = heuristic(successor.state, target)
                pq.put((h+newgscore,successor))
    return None
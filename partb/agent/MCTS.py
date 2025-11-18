class MCTS:

    def __init__(self):
        self.Q = defaultdict(int)  # total reward of each node
        self.N = defaultdict(int)  # total visit count for each node
        self.children = dict()  # children of each node

    def choose(self, node):
        "Choose the best successor of node. (Choose a move in the game)"
        if node.is_terminal():
            raise RuntimeError(f"choose called on terminal node {node}")

        if node not in self.children:
            return node.find_random_child()

        def score(n):
            if self.N[n] == 0:
                return float("-inf")  # avoid unseen moves
            return self.Q[n] / self.N[n]  # average reward

        return max(self.children[node], key=score)

    def do_rollout(self, node):
        "Make the tree one layer better. (Train for one iteration.)"
        path = self._select(node)
        leaf = path[-1]
        self._expand(leaf)
        reward = self._simulate(leaf)
        self._backpropagate(path, reward)

    def _select(self, node):
        "Find an unexplored descendent of `node`"
        path = []
        while True:
            path.append(node)
            if node not in self.children or not self.children[node]:
                # node is either unexplored or terminal
                return path
            unexplored = self.children[node] - self.children.keys()
            if unexplored:
                n = unexplored.pop()
                path.append(n)
                return path
            node = self._uct_select(node)  # descend a layer deeper

    def _expand(self, node):
        "Update the `children` dict with the children of `node`"
        if node in self.children:
            return  # already expanded
        self.children[node] = node.find_children()

    def _simulate(self, node):
        "Returns the reward for a random simulation (to completion) of `node`"
        invert_reward = True
        while True:
            if node.is_terminal():
                reward = node.reward()
                return 1 - reward if invert_reward else reward
            node = node.find_random_child()
            invert_reward = not invert_reward

    def _backpropagate(self, path, reward):
        "Send the reward back up to the ancestors of the leaf"
        for node in reversed(path):
            self.N[node] += 1
            self.Q[node] += reward
            reward = 1 - reward  # 1 for me is 0 for my enemy, and vice versa

    def _uct_select(self, node):
        "Select a child of node, balancing exploration & exploitation"

        # All children of node should already be expanded:
        assert all(n in self.children for n in self.children[node])

        log_N_vertex = math.log(self.N[node])

        def uct(n):
            "Upper confidence bound for trees"
            return self.Q[n] / self.N[n] + self.exploration_weight * math.sqrt(
                log_N_vertex / self.N[n]
            )

        return max(self.children[node], key=uct)



from referee.game import PlayerColor, Action, PlaceAction, Coord
import copy

class Node:
    def __init__(self, board, parent):
        self.state = copy.deepcopy(board)
        self.pa = null
        self.parent = parent
        self.wins = 0
        self.visits = 0
        self.children=[]
        self.possiblemoves=[]
    
    def __eq__(self, other):
        return self.state == other.state
    
    def set_parent(self, node):
        self.parent = node

    def find_children(self):
        "All possible successors of this board state"
        return set()

    def find_random_child(self):
        "Random successor of this board state (for more efficient simulation)"
        return None

    def is_terminal(self):
        "Returns True if the node has no children"
        return True

    def reward(self):
        "Assumes `self` is terminal node. 1=win, 0=loss, .5=tie, etc"
        return 0

    def __hash__(self):
        "Nodes must be hashable"
        return 123456789

    #board arithmetic#

    def get_successor_placeactions(self):
        directions = [Direction.Up, Direction.Down, Direction.Left, Direction.Right]
        placeactions = []

        ##maybe i should do for d2 in directions - d1???? just cause here i can have 2 of the same coordinates????
        ## of i can just remove any placeaction that contains 2 of the same coordinates
        
        for coord,color in self.state.items():
            if color == PlayerColor.RED: 
                
                for d1 in directions:
                    b1 = coord + d1
                    if b1 in self.state:
                        continue
                    
                    for d2 in directions:
                        b2 = b1 + d2
                        if (b2 in self.state) or (b2 == coord):
                            continue
                        
                        for d3 in directions:
                            b3 = b2 + d3
                            if (b3 in self.state) or (b3 == b1) or (b3 == coord):
                                continue
                            
                            for d4 in directions:
                                b4 = b3 + d4
                                if (b4 in self.state) or (b4 == b2) or (b4 == b1) or (b4 == coord):
                                    continue
                                else: #this means you can oficially make a place action
                                    possiblemove = PlaceAction(b1, b2, b3, b4)
                                    #print(f"place action tested is: {possiblemove.coords}")
                                    placeactions.append(possiblemove)
        return placeactions
    
    def get_successor_states(self, pa, target):
        states = []
        possiblemoves = pa
        for move in possiblemoves:
            newboard = copy.deepcopy(self.state)
            for block in move.coords:
                newboard[block] = PlayerColor.RED
            
            check_and_clear(newboard, target)
            newnode = Node(newboard, move, self)
            states.append(newnode)

        return states


        # COMP30024 Artificial Intelligence, Semester 1 2024
# Project Part B: Game Playing Agent

from referee.game import PlayerColor, Action, PlaceAction, Coord
import random
import math
import copy
numberOfSimulations = 10


class Agent:
    """
    This class is the "entry point" for your agent, providing an interface to
    respond to various Tetress game events.
    """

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
    



    def action(self, **referee: dict) -> Action:
        """
        This method is called by the referee each time it is the agent's turn
        to take an action. It must always return an action object. 
        """
        tree = Node(self.state, null) #at the begining the tree is just the given state
        for i in range(numberOfSimulations): #Instead of time remaining for now, change it after
            leaf = select(tree)
            child = expand(leaf)
            result = simulate(child)
            backpropagate(result,child)






    



        # Below we have hardcoded two actions to be played depending on whether
        # the agent is playing as BLUE or RED. Obviously this won't work beyond
        # the initial moves of the game, so you should use some game playing
        # technique(s) to determine the best action to take.
        match self._color:
            case PlayerColor.RED:
            case PlayerColor.BLUE:
       

    def update(self, color: PlayerColor, action: Action, **referee: dict):
        """
        This method is called by the referee after an agent has taken their
        turn. You should use it to update the agent's internal game state. 
        """
        # place the placeaction on the board dictionary
        place_action: PlaceAction = action
        c1, c2, c3, c4 = place_action.coords
        print(f"Testing: {color} played PLACE action: {c1}, {c2}, {c3}, {c4}")
        for coord in place_action.coord:
            self.board[coord] = color
        
        #switch whos playing
        if self.player == PlayerColor.RED:
            self.player = PlayerColor.BLUE
        else:
            self.player = PlayerColor.RED


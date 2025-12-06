from .dice import Colors, color_formatters, Sums
import math

class Entry:
    def __init__(self, value):
        self.value = value 
        self.crossed = False
    def __repr__(self):
        if self.crossed == False:
            return f"[{self.value}]"
        else:
            return f"[\033[9m{self.value}\033[29m]"
    def cross(self):
        self.crossed = True
    def __int__(self):
        return 1 if self.crossed else 0
    def __radd__(self, other):
        if isinstance(other, int):
            return other + int(self)
        
class Row:
    def __init__(self, color, reverse=False):
        if reverse == True:
            self.entries = {i: Entry(i) for i in range(12, 2-1, -1)} 
        else:
            self.entries = {i: Entry(i) for i in range(2,12+1)}
    
        self.bonus_entry = False         
        self.scores = [0, 1, 3, 6, 10, 15, 21, 28, 36, 45, 55, 66, 78]
        self.reverse = reverse
        self.color = color
    def __repr__(self):
        retval = ""
        if self.reverse == True:
            for i in range(12, 2-1, -1):
                retval += str(self.entries[i])
        else:
            for i in range(2, 12+1):
                retval += str(self.entries[i])
        return retval
    def set_bonus(self):
        self.bonus_entry = True
    def cross(self, value):
        self.entries[value].cross()
    @property
    def score(self):
        return self.scores[self.get_crossed_count()]
    def get_leftmost_move(self):
        winner = None
        if self.reverse == True:
            for i in range(2, 12+1):
                if self.entries[i].crossed == False:
                    winner = i 
                else:
                    break
        else:
            for i in range(12, 2-1, -1):
                if self.entries[i].crossed == False:
                    winner = i
                else:
                    break
        return winner
            
    def get_crossed_count(self):
        return sum(self.entries.values())
    
    def calculate_missed_potential(self, value):
        if self.reverse == True:
            left = self.get_leftmost_move()
            if left < value:
                missed = None
            else:
                missed = left - value
        else:
            left = self.get_leftmost_move()
            if left > value:
                missed = None
            else:
                missed = value - left 
        return missed 

class Scorecard:
    def __init__(self):
        self.color_order = [Colors.R, Colors.Y, Colors.G, Colors.B]
        self.rows = {
            Colors.R: Row(Colors.R),
            Colors.Y: Row(Colors.Y),
            Colors.G: Row(Colors.G, reverse=True),
            Colors.B: Row(Colors.B, reverse=True),
        }
        
        self.penalties = 0
        
    def __repr__(self):
        retval = ""
        for color in self.color_order:
            retval += f"{color_formatters[color]}" + str(self.rows[color])+"\n"
        retval = retval.rstrip("\n")
        retval += "\033[0m"
        return retval
    
    def get_score(self):
        score = 0
        for _, row in self.rows.items():
            score += row.score
        score -= (self.penalties * 5)
        return score
    
class BehaviorModel:
    def __init__(self):
        self.penalty_weight = 1.0
        self.score_potential_weight = 0.2
        self.non_turn_score_potential_weight = 1.0


class Player:
    def __init__(self):
        self.card = Scorecard()
        self.behavior = BehaviorModel()
        
    def pick_brute_force(self, options: Sums):
        # figure out optimal moves
        moves = {}
        # options:
        # - just white
        # - just color
        # - white then color together
        # - white then color separate
        for color, row in self.card.rows.items():
            opts = options[color]
            lowest = row.get_leftmost_move()
            print(opts, lowest)
            
    def check_non_turn_roll(self, options: Sums):
        roll = options.public_value 

        lowest_h = math.inf 
        lowest_row = None
        for _, row in self.card.rows.items():
            missed_potential = row.calculate_missed_potential(roll)
            # for now, only play if we are at most skipping 1 blank square
            # print(f"Row {_} move {roll} potential miss {missed_potential}")
            if missed_potential:
                if missed_potential <= self.behavior.non_turn_score_potential_weight:
                    if missed_potential < lowest_h:
                        lowest_h = missed_potential 
                        lowest_row = row 
        if lowest_row is not None:
            lowest_row.cross(roll)
            print(f"Crossing {roll} of color {lowest_row.color}")
                
                
            
    
class QwixxGame:
    def __init__(self):
        pass
    
    
    


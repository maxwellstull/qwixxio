from .dice import Colors, color_formatters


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
    
    def __init__(self):
        self.entries = {i: Entry(i) for i in range(2,12+1)}
        self.bonus_entry = False         
        self.scores = [0, 1, 3, 6, 10, 15, 21, 28, 36, 45, 55, 66, 78]
        
    def __repr__(self):
        retval = ""
        for i in range(2, 12+1):
            retval += str(self.entries[i])
        return retval
    def set_bonus(self):
        self.bonus_entry = True
    @property
    def score(self):
        return sum(self.entries.values())

class Scorecard:
    def __init__(self):
        self.color_order = [Colors.R, Colors.Y, Colors.G, Colors.B]
        self.rows = {color: Row() for color in self.color_order}
        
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
        

class Player:
    def __init__(self):
        self.card = Scorecard()
    
    
class QwixxGame:
    def __init__(self):
        pass
    
    
    


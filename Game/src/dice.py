from enum import Enum 
import random 


class Colors(Enum):
    UNKNOWN=0
    R=1
    Y=2
    G=3
    B=4
    W1=5
    W2=6
    
    
color_formatters = {Colors.W1:"\033[0m",Colors.W2:"\033[0m",Colors.R:"\033[91m",Colors.Y:"\033[93m",Colors.G:"\033[92m",Colors.B:"\033[94m"}

class ColorSum:
    def __init__(self, lower, upper):
        self.lower = lower
        self.upper = upper
    
    def __repr__(self):
        return f"[{self.lower}, {self.upper}]"


class Sums:
    def __init__(self, dice: dict):
        base1 = dice[Colors.W1]
        base2 = dice[Colors.W2]
        
        self.public_value = base1 + base2 
        self.color_results = {}
        for die, value in dice.items():
            if die == Colors.W1 or die == Colors.W2:
                continue
            lower = min(dice[die] + base1, dice[die] + base2)
            upper = max(dice[die] + base1, dice[die] + base2)
            self.color_results[die] = ColorSum(lower, upper)
    
    def __getitem__(self, key):
        if key == Colors.W1 or key == Colors.W2:
            return self.public_value
        return self.color_results[key]
    
    def __repr__(self):
        order = [Colors.R, Colors.Y, Colors.G, Colors.B]
        parts = []
        # show public value first (white formatting)
        parts.append(f"{color_formatters[Colors.W1]}public: {self.public_value}\033[0m")
        # then show each color in R, Y, G, B order with its two sums
        for c in order:
            vals = self.color_results.get(c)
            if vals is None:
                parts.append(f"{color_formatters[c]}{c.name}\033[0m: None")
            else:
                parts.append(f"{color_formatters[c]}{c.name}\033[0m: {vals}")
        retval = " | ".join(parts)
        return retval
class QwixxDice:
    def __init__(self):
        self.dice = {}
        self.all_dice = [Colors.W1, Colors.W2, Colors.R, Colors.B, Colors.G, Colors.Y]
        self.active_dice = self.all_dice[:]
        
    def roll_dice(self):
        for die in self.active_dice:
            self.dice[die] = random.randint(1,6)
    def roll(self):
        self.roll_dice()
    def get_dice(self):
        return self.dice
    def disable_die(self, die):
        if die in self.active_dice:
            self.active_dice.remove(die)
    def reset(self):
        self.active_dice = self.all_dice[:]
    def __repr__(self):
        retval = "Roll: "
        for die in self.dice:
            retval += f"{color_formatters[die]}{die.name}\033[0m: {self.dice[die]} "
        return retval
    def __get__(self, key):
        return self.dice.get(key, None)
    
    def get_combinations(self):
        if len(self.dice) > 0:
            return Sums(self.dice)
        return None
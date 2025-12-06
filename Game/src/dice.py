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

class Sums:
    def __init__(self):
        self.sums = {
            
        }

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
    def get_sums(self):
        pass
# from Game.src.game import QwixxGame
from Game.src.dice import QwixxDice
from Game.src.game import Scorecard, Player


def main():
    print("Hello, World!")
    d = QwixxDice()
    
    p = Player()
    for _ in range(0,10):
        d.roll()
        print(d)
        c = d.get_combinations()
        print(c)
        # p.pick_brute_force(c)
        p.check_non_turn_roll(c)
        
        print(p.card)
    # print(s.get_score())
    

if __name__ == "__main__":
    main()
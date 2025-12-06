# from Game.src.game import QwixxGame
from Game.src.dice import QwixxDice
from Game.src.game import Scorecard


def main():
    print("Hello, World!")
    d = QwixxDice()
    for _ in range(0,10):
        d.roll()
        print(d)
        
    s = Scorecard()
    print(s)
    print(s.get_score())

if __name__ == "__main__":
    main()
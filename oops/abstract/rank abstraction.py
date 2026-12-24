from abc import ABC, abstractmethod 
class Rank(ABC):
    @abstractmethod
    def achived(self, name):
        pass
class brownsrank:
    def achived(self, name):
        print(f"{name} achieved browns rank ")
class silverrank:
    def achived(self, name):
        print(f"{name} achieved silver rank ")
class goldrank:
    def achived(self, name):
        print(f"{name} achieved gold rank ")
class character:
    def __init__(self, character, rank:Rank):
        self.character = character
        self.rank = rank 
    def show_rank(self):
        self.rank.achived(self.character)

player1 = character("Zoro", brownsrank())
player1.show_rank()

player2 = character("luffy", goldrank())
player2.show_rank()
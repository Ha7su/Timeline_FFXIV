# players.py
class Player:
    def __init__(self, name):
        self.name = name
        self.abilities = []
    
    def add_ability(self, ability):
        self.abilities.append(ability)
    
    def remove_ability(self, ability):
        if ability in self.abilities:
            self.abilities.remove(ability)

# abilities.py
class Ability:
    def __init__(self, name, start_time, duration, cooldown, color):
        self.name = name
        self.start_time = start_time
        self.duration = duration
        self.cooldown = cooldown
        self.color = color
        self.uses = []  # List of (start_time, end_time) tuples
    
    def add_use(self, time):
        end_time = time + self.duration
        self.uses.append((time, end_time))
    
    def remove_use(self, time):
        self.uses = [(s, e) for s, e in self.uses if abs(s - time) > 0.5]
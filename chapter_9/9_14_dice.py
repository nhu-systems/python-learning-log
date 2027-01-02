from random import randint

class Die:
    def __init__(self, sides=6):
        self.sides = sides

    def roll_die(self):
        """Print a random number between 1 and the number of sides."""
        print(randint(1, self.sides))


six_sided_die = Die()
ten_sided_die = Die(10)
twenty_sided_die = Die(20)

for die in (six_sided_die, ten_sided_die, twenty_sided_die):
    print(f"\nRolling a {die.sides}-sided die:")
    for _ in range(10):
        die.roll_die()

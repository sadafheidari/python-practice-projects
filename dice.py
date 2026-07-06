# write a program to roll 2 dices


""""" first method
results=(1,2,3,4,5,6)

import random
first=random.choice(results)
second=random.choice(results)
print(f'{first,second}')
"""



#second method with class
import random
class Dice:
    def roll(self):
        first= random.randint(1,6)
        second = random.randint(1, 6)
        return first,second
dice=Dice()
print(dice.roll())
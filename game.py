class user():
    def __init__(self, name, power):
        self.name = name
        self.power = power
    def attack(self):
        self.power


class elves(user):
    type1 = 'elf'

    def attack(self):
        print(f'the elf {self.name} has used magic with the power {self.power}')
        p = self.power
        if p >= 100:
            print(
                "u have stuck the oppent by lightning yay!! :) their power has been reduced by 30!!! ")
        elif p < 100:
            print(
                "oh uh! the oppent is stronger and has striked u, ur power has decreased by 30")
            print(f'now ur power is {p-30} :<, better luck next time')


class Archers(user):
    type1 = 'Archer'

    def attack(self):
        print(
            f'the archer {self.name} has used arrows with the power {self.power}')
        p = self.power
        if p >= 100:
            print(
                "u have stuck the oppent right on the head yay!! :) their power has been reduced by 30!!! ")
        elif p < 100:
            print(
                "oh uh! the oppent is stronger and has striked u, ur power has decreased by 30")
            print(f'now ur power is {p-30} :<, better luck next time')

while True:
    c = int(input('''hey welcome to the game :>, \n *press 1 for being an magical elf \n *press 2 for being an arrow weilding archer \n Enter here:'''))
    if c == 1:
        e = input("enter ur elf name here:")
        p = int(input('enter ur power here in numbers upto any digits:'))
        elf1 = elves(e, p)
        elf1.attack()
    elif c == 2:
        A = input("enter ur archer name here:")
        p = int(input('enter the power of ur arrow here in numbers upto any digits:')) 
        archer1 = Archers(A, p)
        archer1.attack()
    t=input('do u want to continue?? if yes press 1 if not press any key :]')
    if t!= '1':
        print('thx for playing the game ;>, stay cool')
        break 



    
    



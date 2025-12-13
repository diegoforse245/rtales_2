class Walker:
    def pain(self):
        return "My back hurts"


class Speaker:
    def anecdote(self):
        return "Do you know why programists dont like nature?"

class Speaker_2:
    def contiue(self):
        return "Because theres many bugs"

class Human(Walker, Speaker, Speaker_2):
    pass


human = Human()
print(human.pain())
print(human.anecdote())
print(human.contiue())
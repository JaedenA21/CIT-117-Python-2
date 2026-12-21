

from Numerology import Numerology


class NumerologyLifePathDetails(Numerology):

    def __init__(self, sName, sDOB):
        super().__init__(sName, sDOB)

    @property
    def Name(self):
        return super().getName()

    @property
    def Birthdate(self):
        return super().getBirthdate()

    @property
    def LifePath(self):
        return super().getLifePath()

    @property
    def BirthDay(self):
        return super().getBirthDay()

    @property
    def Attitude(self):
        return super().getAttitude()

    @property
    def Soul(self):
        return super().getSoul()

    @property
    def Personality(self):
        return super().getPersonality()

    @property
    def PowerName(self):
        return super().getPowerName()

    @property
    def LifePathDescription(self):
        descriptions = {
            1: "The Independent",
            2: "The Mediator",
            3: "The Performer",
            4: "The Teacher/Truth Seeker",
            5: "The Adventurer",
            6: "The Inner Child",
            7: "The Naturalist",
            8: "The Executive",
            9: "The Humanitarian"
        }
        return descriptions[self.LifePath]

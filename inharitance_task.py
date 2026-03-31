from typing import Any, Type

class Base:
    pass

class SomeClass(Base):
    def say_word(self, word: str) -> str:
        return f"I can say a word! Look {word}"

class OtherClass(Base):
    def have_a_nice_day(self, person: str) -> str:
        return f"Hey {person}! Have a nice day "

class NoInharitance:
    def go_to_sleep(self, time: str) -> str:
        return f"Hey you! go to bed it`s already {time}"

def inherit_check(target_class: Type[Any]) -> None:
    if issubclass(target_class, Base):
        print(f"The {target_class.__name__} is ours")
    else:
        print("I dunno him")

inherit_check(SomeClass)
inherit_check(OtherClass)
inherit_check(NoInharitance)
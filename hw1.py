# Human


#Encapsulation
#Properties

class HumanEncapsulation:
    def __init__(self, name, age):
        self.__name = name        # maked private (with usig .__)
        self.__age = age          # maked private

    @property
    def age(self):                #متدی که مقدار میخواندgetter
        return self.__age

    @age.setter
    def age(self, value):         # اعتبار سنجی و کنترل setter
        if value < 0:
            raise ValueError("Age cannot be negative")
        self.__age = value

#Inheritance

class Human:
    def speak(self): return "I am a human"

class Student(Human):
    def study(self): return "I study"


#polymorphism

class Baby(Human):
    def speak(self): return "cry"

class Adult(Human):
    def speak(self): return "Hello"


#Abstraction (ABC) 
#Abstract Base Class
# (LivingBeing + HumanAB) 

from abc import ABC, abstractmethod

class LivingBeing(ABC):
    @abstractmethod
    def breathe(self): pass

class HumanAB(LivingBeing):
    def breathe(self): return "Breathing..."


#Association

class Phone:
    def call(self): return "Calling..."

class HumanAssociation:
    def __init__(self, phone: Phone):
        self.phone = phone


#Aggregation

class Trait: pass

class HumanAggregation:
    def __init__(self, traits):
        self.traits = traits   # traits live independently


#Composition

class Heart:
    def beat(self): return "Beat beat"

class HumanComposition:
    def __init__(self):
        self.heart = Heart()   # heart dies if human die


#Dependency

class Calculator:
    def add(self, a, b): return a + b

class HumanDependency:
    def use_calculator(self, calc: Calculator):
        return calc.add(2, 3)


#Interface / Protocol

from typing import Protocol

class Walkable(Protocol):
    def walk(self): ...

class HumanProtocol:
    def walk(self): return "Walking..."




#Method Overloading (Python style)

class HumanOverload:
    def greet(self, name=None):
        if name:
            return f"Hello {name}"
        return "Hello"


#Operator Overloading

class HumanOp:
    def __init__(self, age): self.age = age
    def __add__(self, other): return self.age + other.age


#Class, Static & Instance Methods

class HumanMethods:
    def instance_method(self): return "instance"

    @classmethod
    def class_method(cls): return "class"

    @staticmethod
    def static_method(): return "static"




#Magic / Special Methods

class HumanMagic:
    def __init__(self, name): self.name = name
    def __str__(self): return f"Human: {self.name}"


#Composition Over Inheritance

class Leg:
    def move(self): return "Moving leg"

class HumanCompositionBetter:
    def __init__(self):
        self.leg = Leg()   # prefer composition instead of inheriting Leg


#Duck Typing
def make_speak(obj): return obj.speak()



#Modules, Packages, Namespaces
#Exception Handling & Custom Exceptions
class AgeError(Exception): pass

class HumanException:
    def set_age(self, age):
        if age < 0: raise AgeError("Age cannot be negative")
        self.age = age


#Simple Testing Example
import unittest

class TestHuman(unittest.TestCase):
    def test_speak(self):
        self.assertEqual(Human().speak(), "I am a human")


#Design Pattern (Factory)

class HumanFactory:
    @staticmethod
    def create_child(): return HumanOp(5)


#Immutability & Value Objects
from dataclasses import dataclass

@dataclass(frozen=True)
class NameVO:
    first: str
    last: str



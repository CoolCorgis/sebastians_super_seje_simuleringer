from collections.abc import Callable
from typing import Any
import numpy as np 


class RandomInput:
    """Base class for inputs that provide values to a Monte Carlo simulation."""
    def sample(self, rng: np.random.Generator) -> Any:
        """Return a value using the supplied random number generator."""
        raise NotImplementedError("Subclasses must implement sample().") #If the daughterclass under this class does not make a .sample function we will raise an error.

class Model(RandomInput): # By putting `RandomInput` in () we indicate to python that `Model` must follow its blueprint
                          # This is called "inheritance"; `Model` is now a daugther class of `RandomInput`
                          #   and we can use `RandomInput` when we type hint it. 
    def __init__(self, model: Callable[[np.random.Generator], Any]) -> None:
        self.model = model # store the function as an attribute

    def sample(self, rng: np.random.Generator) -> Any:
        return self.model(rng) # when asking for a random number, return call the provided model function

class Constant(RandomInput):

    """Represent an input with a fixed value."""

    def __init__(self,value:float)->None:
        """saves the constant value"""
        self.value = value

    def sample(self,rng: np.random.Generator)->float:
        """Return the constant value, rng is unused"""
        return self.value
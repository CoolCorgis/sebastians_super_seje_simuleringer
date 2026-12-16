from collections.abc import Callable
from typing import Any
import numpy as np 


class RandomInput:
    """Base class for inputs that provide values to a Monte Carlo simulation."""
    def sample(self, rng: np.random.Generator) -> Any:
        """Return a value using the supplied random number generator."""
        raise NotImplementedError("Subclasses must implement sample().") #If the daughterclass under this class does not make a .sample function we will raise an error.

class Model(RandomInput):
    """ A Model class so the user can themselves define a distribution for it to use.""" 
    def __init__(self, model: Callable[[np.random.Generator], Any]) -> None:
        """ Stores the Callable model as an attribute"""
        self.model = model 
        
    def sample(self, rng: np.random.Generator) -> Any:
        """when asking for a random number, return call the provided model function"""
        return self.model(rng) 

class Constant(RandomInput):

    """Represent an input with a fixed value."""

    def __init__(self,value:float)->None:
        """saves the constant value"""
        self.value = value

    def sample(self,rng: np.random.Generator)->float:
        """Return the constant value, rng is unused"""
        return self.value

class Empirical(RandomInput):

    """Draws randomly from a set/list/tuple of empirical data"""
    def __init__(self,values: list[float] | tuple[float, ...] | set[float])->None:
        """ stores the values as a list"""
        self.values=list(values)
    def sample(self, rng: np.random.Generator)->float:
        """Draw one observation"""
        return float(rng.choice(self.values))
import numpy as np
from .kinds import RandomInput

#here i will be defining the standard inputs we will use like Normal, Poisson and Uniform distrubutions.

class Normal(RandomInput):
    """ Represents a Normal distribution"""
    def __init__(self, mean: float, std: float)->None:
        """ Define the distribution's mean and standard deviation"""
        self.mean=mean
        self.std=std
    def sample(self,rng: np.random.Generator)->float:
        """ draws a value from a normal distribution using the classes attributes """
        return rng.normal(self.mean,self.std)

class Poisson(RandomInput):
    """ Represents a Poisson distribution"""
    def __init__(self, lam: float)->None:
        """ Define the distribution's lam"""
        self.lam=lam
    def sample(self,rng: np.random.Generator)->int:
        """ draws a value from a poisson distribution using the classes attribute """
        return rng.poisson(self.lam)

class Uniform(RandomInput):
    """ Represemts a uniform distribution"""
    def __init__(self,low: float, high: float)->None:
        """ store the high and low of the uniform representing respectively the high and low ends of the distribution from which to draw from """
        self.high=high
        self.low=low
    def sample(self,rng: np.random.Generator)->float:
        """ Draws a value fromn the uniform distribution"""
        return rng.uniform(self.low,self.high)

class Boolean(RandomInput):
    """ Represents a random boolean distribution with a probability p of being True """
    def __init__(self, p: float)->None:
        if not 0 <=p<=1:
            raise ValueError("p must be between 0 and 1")
        self.p=p
    def sample(self,rng: np.random.Generator):
        """ Draws a sample from the distribution"""
        return rng.random() < self.p

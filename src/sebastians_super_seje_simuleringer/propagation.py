from collections.abc import Callable
import numpy as np
from .kinds import RandomInput

def propagate(function: Callable, inputs: list[RandomInput],N: int, rng: np.random.Generator) -> np.ndarray:
    '''propagates error using montecarlo method.
    Args: 
        function: The function that ties your inputs together to propagete over
        inputs: takes a list of RandomInput classtypes so we can use their respective .sample functions
            the inputs are of course to be chronological to the order they are called in the function
        N: an integer determining the number of simulated data points for all inputs
        rng: a random number generator from numpy
    Returns:
        A numpy array with the monte carlo simulated datapoints for the functions output
    '''

    results = [] # an empty list to store our function values

    for _ in range(N):
        values = [input_variable.sample(rng) for input_variable in inputs] #save a list of values, one for each input using its .sample function
        results.append(function(*values)) #append the corresponding function value to the list

    return np.array(results)
            




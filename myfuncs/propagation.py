from collections.abc import Callable
import numpy as np

def propagate(func: Callable, var: list,N_sim: int,seed :int) -> np.ndarray:
    ''' Function that propagates error using montecarlo method.
    Args:
        func: The function that ties your varaibles together to propagete over
        var: one of the following formats is used for each variable then all placed in a list according to the sequence they are called in func
            ("normal", mean, sigma) #(str,float,float)
            ("poisson",mean) #(str,float)
            ("constant",value) #(str,float)
            ("empirical", values) #(str,list), values being a list of datapoints to randomly draw from
            ("uniform", low, high) 
        N_sim: an integer determining the number of simulated data points for all variables
        seed: an integer determining the random number generators seed.
    Returns:
        A numpy array with the monte carlo simulated datapoints for the functions output
    '''
    rng = np.random.default_rng(seed) #Number generator

    var_arrays=[] # list to fill with generated arrays
    for i in var: # loop over different arrays to be generated
        if i[0]=="normal": # normal distrubution
            var_arrays.append(rng.normal(i[1],i[2],size=N_sim))
        elif i[0]=="poisson": #poisson distrubution
            var_arrays.append(rng.poisson(i[1],size=N_sim))
        elif i[0]=="constant": #constant distrubution
            var_arrays.append(np.full(N_sim,i[1]))
        elif i[0]=="empirical": #empirical values distrubution
            var_arrays.append(rng.choice(i[1], size=N_sim, replace=True))
        elif i[0]=="uniform": #uniform distrubtion with random sampling
            var_arrays.append(rng.uniform(i[1],i[2],size=N_sim))

        else:
            raise ValueError(f"{i[0]} is an Unknown distrubution")
    return func(*var_arrays)
        




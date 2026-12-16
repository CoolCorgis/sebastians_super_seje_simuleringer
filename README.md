# A Python Package for Ease-of-use Uncertainty Propagation

## Why this exists
- The package mainly revolves around the propagate function which uses different distributions to estimate error using monte_carlo simulations
- The package includes a number of classes representing different distributions to be used in the propagate function and a Model distribution which lets you make your own

## Installation
Clone the repository and navigate to its folder:

```bash
git clone https://github.com/CoolCorgis/sebastians_super_seje_simuleringer.git
cd sebastians_super_seje_simuleringer
```

Activate your existing Conda environment: remember to replace datf if thats not your environment name

```bash
conda activate datf
```

Install the package into the active environment:

```bash
python -m pip install -e .
```

The `-e` option installs the package in editable mode, so changes to
the source code do not require reinstallation.

You can now import the package whenever this environment is active:

```python
import sebastians_super_seje_simuleringer as ssss
```

## Main API

The package uses classes to define the inputs we want to simulate.
Each input has a `.sample(rng)` method which returns one value.
This lets the propagation function use different inputs without
needing to know how each one draws its values.

### RandomInput

`RandomInput` is the base class for the inputs. It defines the
`.sample(rng)` method that the other classes implement.
If an input does not provide an implementation, calling this
method will raise a `NotImplementedError`.

### Input types

In `kinds.py` I have defined three basic input types:

- `Constant(value)` always returns the same value.
- `Empirical(values)` draws randomly from the given observations
  with replacement.
- `Model(model)` takes a function that receives a NumPy random
  number generator and returns a value. This lets the user define
  their own distributions or simulations.

In `standards.py` I have also defined some standard distributions:

- `Normal(mean, std)` draws from a normal distribution with the
  given mean and standard deviation.
- `Poisson(lam)` draws an integer number of events with mean `lam`.
- `Uniform(low, high)` draws uniformly between the given bounds.
- `Boolean(p)` draws a boolean true with probability p

### propagate

`propagate(function, inputs, N, rng)` uses Monte Carlo simulation
to propagate the uncertainty of the inputs through a function.

For each simulation it draws one value from each input using
`.sample(rng)` and passes these values to the function.
The inputs must be in the same order as the function's arguments.

This is repeated `N` times, and the outputs are returned
as a NumPy array. The user supplies the random number generator,
so the results can be reproduced by using the same seed.

## Minimal Example

```python
import numpy as np
import sebastians_super_seje_simuleringer as ssss


def function(x: float, y: float) -> float:
    """Find the distance from the origin using x and y coordinates."""
    return float(np.sqrt(x**2 + y**2))


# Say the x coordinate follows a normal distribution and y is constant.
X = ssss.Normal(10, 0.1)
Y = ssss.Constant(5)

rng = np.random.default_rng(42)

# Simulate 10000 values of the radius.
radii = ssss.propagate(function, [X, Y], 10000, rng)

# Print the simulated mean and standard deviation.
print(radii.mean(), radii.std())
```
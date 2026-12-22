import numpy as np

def calculate_return(weights, returns):
    weights = np.array(weights)
    returns = np.array(returns)
    return sum(weights * returns)
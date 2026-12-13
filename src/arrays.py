"""Week 9 - NumPy for a genes x samples count matrix."""
import numpy as np


def cpm(counts: np.ndarray) -> np.ndarray:
    """Counts per million, computed per sample (column)."""
    CountsToFloat=np.asarray(counts,dtype=float)
    total=CountsToFloat.sum(axis=0)
    if np.any(total<=0):
        raise ValueError("The sample could not be zero count")
    results=(CountsToFloat/total) *1000000
    return results 
     
def log2p(x: np.ndarray, pseudocount: float = 1.0) -> np.ndarray:
    """log2(x + pseudocount); the pseudocount avoids log2(0)."""
    if pseudocount<=0:
        raise ValueError ("Invalid pseudocount")
    x=np.asarray(x,dtype=float)
    if np.any(x<0):
        raise ValueError ("X value could be not negative")
    return np.log2(x+pseudocount)


def zscore_rows(x: np.ndarray) -> np.ndarray:
    """Standardise each row (gene) to mean 0 and standard deviation 1.

    Uses the population standard deviation. Rows with zero variance become 0.0.
    """
    x=np.asarray(x,dtype=float)
    mean=x.mean(axis=1,keepdims=True)
    std=x.std(axis=1,keepdims=True)
    top=x-mean
    bottom=std
    z=np.divide(top,bottom,out=np.zeros_like(top),where=bottom>0)
    return z

def top_variable(x: np.ndarray, n: int) -> np.ndarray:
    """Indices of the n rows with the highest variance, most variable first."""
    x=np.asarray(x,dtype=float)
    variance=x.var(axis=1)
    order=np.argsort(-variance,kind="stable")
    return order[:n]
    

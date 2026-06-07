import numpy as np
from numpy.typing import NDArray


class Solution:

    def softmax(self, z: NDArray[np.float64]) -> NDArray[np.float64]:
        # z is a 1D NumPy array of logits
        # Hint: subtract max(z) for numerical stability before computing exp
        # return np.round(your_answer, 4)
        demon = 0
        max_z = max(z)

        for i in z:
            demon += np.exp(i- max_z)
        
        arr = []

        for i in z:
            arr.append(np.exp(i-max_z)/demon)
        
        return np.round(arr, 4)
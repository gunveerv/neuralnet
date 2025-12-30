import numpy as np

class NeuralNetwork: 
    def __init__(self, shape):
        self.shape = shape 
        self.weights = np.zeros(self.shape)
        self.biases = np.zeros(self.shape)


nn = NeuralNetwork((2,2))

print(nn.biases)

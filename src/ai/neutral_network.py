"""Simple neural network for adaptive AI"""

import numpy as np
from config import LEARNING_RATE, NN_HIDDEN_LAYERS

class NeuralNetwork:
    """Simple feedforward neural network"""
    
    def __init__(self, input_size, output_size, hidden_layers=None):
        self.input_size = input_size
        self.output_size = output_size
        self.hidden_layers = hidden_layers or NN_HIDDEN_LAYERS
        
        # Initialize weights
        self.weights = []
        self.biases = []
        
        layer_sizes = [input_size] + self.hidden_layers + [output_size]
        
        for i in range(len(layer_sizes) - 1):
            w = np.random.randn(layer_sizes[i], layer_sizes[i+1]) * 0.1
            b = np.zeros((1, layer_sizes[i+1]))
            self.weights.append(w)
            self.biases.append(b)
    
    def forward(self, x):
        """Forward pass through network"""
        activation = x
        activations = [x]
        
        for i in range(len(self.weights)):
            z = np.dot(activation, self.weights[i]) + self.biases[i]
            if i < len(self.weights) - 1:
                activation = self.relu(z)
            else:
                activation = self.softmax(z)
            activations.append(activation)
        
        return activation, activations
    
    def predict(self, x):
        """Make prediction"""
        output, _ = self.forward(x)
        return output
    
    def train(self, x, y, learning_rate=None):
        """Simple gradient descent update"""
        lr = learning_rate or LEARNING_RATE
        
        # Forward pass
        output, activations = self.forward(x)
        
        # Backward pass (simplified)
        error = output - y
        
        for i in range(len(self.weights) - 1, -1, -1):
            grad_w = np.dot(activations[i].T, error)
            grad_b = np.sum(error, axis=0, keepdims=True)
            
            self.weights[i] -= lr * grad_w
            self.biases[i] -= lr * grad_b
            
            if i > 0:
                error = np.dot(error, self.weights[i].T) * self.relu_derivative(activations[i])
    
    @staticmethod
    def relu(x):
        """ReLU activation"""
        return np.maximum(0, x)
    
    @staticmethod
    def relu_derivative(x):
        """ReLU derivative"""
        return (x > 0).astype(float)
    
    @staticmethod
    def softmax(x):
        """Softmax activation"""
        exp_x = np.exp(x - np.max(x, axis=1, keepdims=True))
        return exp_x / np.sum(exp_x, axis=1, keepdims=True)
    
    def save_weights(self):
        """Save weights and biases"""
        return {
            'weights': [w.copy() for w in self.weights],
            'biases': [b.copy() for b in self.biases]
        }
    
    def load_weights(self, data):
        """Load weights and biases"""
        self.weights = [w.copy() for w in data['weights']]
        self.biases = [b.copy() for b in data['biases']]
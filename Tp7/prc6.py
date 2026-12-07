class MLModel():
    def __init__(self , model_name , learning_rate):
        self.model_name=model_name
        self.learning_rate =learning_rate
    def train(self):
        print(f"Model: {self.model_name}")
        print(f"Training {self.model_name}")
    def predict(self , data):
        print(f"Prediction: {data}")
class LinearRegression(MLModel):
    def __init__(self, model_name, learning_rate):
        super().__init__(model_name, learning_rate)
    def train(self):
        print(f"Model: {self.model_name}")
        print(f"Training {self.model_name}...")
    def predict(self, data):
        print("Prediction: 125.5")

class DecisionTree(MLModel):
    def __init__(self, model_name, learning_rate):
        super().__init__(model_name, learning_rate)
    def train(self):
        print(f"Model: {self.model_name}")
        print(f"Training {self.model_name}")
    def predict(self, data):
        print("Prediction: Class A")
class NeuralNetwork(MLModel):
    def __init__(self, model_name, learning_rate , epochs):
        super().__init__(model_name, learning_rate)
        self.epochs=epochs
    def train(self):
        print(f"Model: {self.model_name}")
        print(f"Epochs: {self.epochs}")
        print(f"Training {self.model_name}")

    def predict(self, data):
        print("Prediction: 0.95")

LR = LinearRegression("Linear Regression", 0.01)
DT = DecisionTree("Decision Tree", 0.05)
NN = NeuralNetwork("Neural Network", 0.001, 100)

print("========== MACHINE LEARNING MODELS ==========\n")

for model in [LR, DT, NN]:
    model.train()
    model.predict([10, 20, 30])
    print()
    
        
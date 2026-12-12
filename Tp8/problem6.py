from abc import ABC , abstractmethod
class Mlmodel(ABC):
    def __init__(self ,name):
         
        self.name=name
    @abstractmethod
    def train(self, X , y):
        pass
    @abstractmethod
    def predict(self ,X):
        pass
class LinearRegression(Mlmodel):
    def __init__(self):  
        super().__init__("Linear Regression")
        self.slope = 0
        self.intercept = 0

    def train(self, X, y):
        print(f"[{self.name}] Training on {len(X)} samples...")  
        self.slope = 2.0
        self.intercept = 1.0

    def predict(self, X):
        return [round(self.slope * x + self.intercept, 2) for x in X]

class DecisionTree(Mlmodel , ):
    def __init__(self, max_depth=3):
        super().__init__("Decision Tree")
        self.max_depth =max_depth
        self.threshold=0

    def train(self, X, y):
        print(f"{self.name} Splitting data up to depth {self.max_depth}...")
        self.threshold = sum(X) / len(X)

    def predict(self, X):
        return [1 if x >= self.threshold else 0 for x in X]

class NeuralNetwork(Mlmodel):
    def __init__(self, layers=3):
        super().__init__("Neural Network")
        self.layers = layers
        self.weight = 0

    def train(self, X, y):
        print(f"[{self.name}] Running forward/backward propagation across {self.layers} layers...")
        
        self.weight = 0.85

    def predict(self, X):
        return [round(x * self.weight, 2) for x in X]

def run_model(model: Mlmodel, X_train, y_train, X_test):
    print(f"--- Running {model.name} ---")
    model.train(X_train, y_train)
    predictions = model.predict(X_test)
    print(f"Predictions for {X_test}: {predictions}\n")

if __name__ == "__main__":
    
    X_train = [1, 2, 3, 4, 5]
    y_train = [3, 5, 7, 9, 11]
    X_test = [2, 6]

    models = [
        LinearRegression(),
        DecisionTree(max_depth=4),
        NeuralNetwork(layers=5)
    ]

    for m in models:
        run_model(m, X_train, y_train, X_test)


    

        
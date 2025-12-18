def neural_network(x, k, b):
    return k * x + b

def get_error(true_prediction, prediction):
    return (true_prediction - prediction) ** 2

inputs = [1, 2, 3]
true_outputs = [3, 5, 7]

for i in range(1000):
    
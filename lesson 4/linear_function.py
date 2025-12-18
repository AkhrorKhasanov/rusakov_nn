inputs = [1, 2, 3]
true_predictions = [3, 5, 7]
learning_rate = 0.05
n = len(inputs)

k = 0
b = 0
epochs = 500

for epoch in range(epochs):
    predictions = [k * xi + b for xi in inputs]
    errors = [-prediction + true_prediction for prediction, true_prediction in zip(predictions, true_predictions)]
    mse = sum(e ** 2 for e in errors) / n
    delta_k = -(2 / n) * sum([xi * e for xi, e in zip(inputs, errors)])
    delta_b = -(2 / n) * sum(errors)
    k -= learning_rate * delta_k
    b -= learning_rate * delta_b

    print(f"Epoch {epoch + 1}: k = {k}, b = {b}, MSE = {mse}")
    
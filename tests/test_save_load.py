from framework import Linear, ReLU, Sigmoid, Sequential

model = Sequential(
    Linear(2, 16),
    ReLU(),
    Linear(16, 1),
    Sigmoid()
)

model.save("model.json")

loaded_model = Sequential(
    Linear(2, 16),
    ReLU(),
    Linear(16, 1),
    Sigmoid()
)

loaded_model.load("model.json")

x = [0.5, 0.7]

pred1 = model.forward(x)
pred2 = loaded_model.forward(x)

print("Original:", pred1)
print("Loaded:", pred2)

assert pred1 == pred2
print("Test passed!")
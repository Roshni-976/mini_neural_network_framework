# Mini Neural Network Framework

A lightweight neural network framework implemented from scratch in Python, based on the **Build It** section of [AI Engineering from Scratch](https://ai-engineering-from-scratch.com/).

The project started as an implementation of the concepts covered in the course. I extended it by independently working through the exercises, implementing additional functionality, and experimenting with different components of a neural network framework.

The goal was to understand what happens behind high-level deep learning APIs by building the underlying components myself.

## Features

- **Core abstractions:** Module and Sequential
- **Layers:** Linear and Batch Normalization
- **Activation functions:** ReLU, Sigmoid and Tanh
- **Regularization:** Dropout
- **Loss functions:** Mean Squared Error and Binary Cross Entropy
- **Optimizers:** Stochastic Gradient Descent (SGD) and Adam
- **Data handling:** Mini-batch DataLoader with shuffling
- **Learning rate scheduling:** Warmup Cosine Scheduler
- **Model serialization:** Save and load model parameters and state using JSON
- **Training:** Forward propagation, backpropagation and mini-batch gradient accumulation

## Experiments

I experimented with a synthetic binary classification problem involving points inside and outside a circle.

The experiments explored different optimizers and the effect of dropout.

| Configuration | Test Accuracy |
|---|---:|
| Adam | 98% |
| SGD | 97% |
| Adam + Dropout (0.3) | 96% |

*These are results from individual runs, not averages across multiple random seeds.*

I also tested model serialization by saving a model's parameters to JSON, loading them into a freshly initialized model, and checking that both models produced identical predictions for the same input.

## Project Structure

```text
mini-neural-network-framework/
│
├── mod10exe.py
├── README.md
└── .gitignore
```

## Getting Started

### Requirements

- Python 3.x

### Run

```bash
python framework.py
```

## What I Learned

Through this implementation, I explored:

- How neural network layers perform forward and backward propagation.
- How gradients flow through sequential modules.
- How optimizers update model parameters.
- How mini-batch gradient accumulation works.
- How dropout and batch normalization contribute to training.
- How learning rate scheduling affects optimization.
- How model parameters and state can be serialized and restored.

## Future Improvements

- Implement Softmax Cross-Entropy Loss for multiclass classification.
- Add L2 regularization / weight decay to Adam.
- Improve architecture reconstruction and serialization validation.
- Refactor the implementation into a modular Python package.
- Add more unit tests and experiments.

## Acknowledgements

This project was inspired by and built alongside the **Build It** section of [AI Engineering from Scratch](https://ai-engineering-from-scratch.com/).

The exercises and additional implementations were completed independently as part of my learning process.

---

*An educational project focused on understanding neural network framework internals through implementation.*
from framework import WarmupCosineScheduler

class DummyOptimizer:
    def __init__(self):
        self.lr = 0.0

    def set_lr(self, lr):
        self.lr = lr


optimizer = DummyOptimizer()

scheduler = WarmupCosineScheduler(
    optimizer=optimizer,
    base_lr=0.01,
    min_lr=0.001,
    warmup_epochs=5,
    total_epochs=20
)

for epoch in range(21):
    scheduler.step(epoch)
    print(f"Epoch {epoch}: LR = {optimizer.lr:.6f}")
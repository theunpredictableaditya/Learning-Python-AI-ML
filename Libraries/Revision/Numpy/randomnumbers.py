import numpy as np

rng = np.random.default_rng()
np.random.seed(seed=1)

print(rng.integers(low=25, high=65, size=(5,4)))
print(np.random.uniform(low=-1, high=1, size=(3, 2)))

fruits = ["Orange", "Apple", "Banana", "Peach", "Blue Berry", "Pappaya"]
print(rng.choice(fruits, size=3))


emojis = ["😂", "✅", "🥱", "🥲", "😎", "😁", "😒"]
print(rng.choice(emojis, size=(5, 5)))
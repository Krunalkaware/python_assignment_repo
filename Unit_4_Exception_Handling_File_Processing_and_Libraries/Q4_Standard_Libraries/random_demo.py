# Unit 4 - Q4(2): random standard library

import random

print("Random integer from 1 to 100:", random.randint(1, 100))

fruits = ["Apple", "Banana", "Mango", "Orange"]
print("Random fruit:", random.choice(fruits))

# shuffle() changes the original list order.
random.shuffle(fruits)
print("Shuffled fruits:", fruits)

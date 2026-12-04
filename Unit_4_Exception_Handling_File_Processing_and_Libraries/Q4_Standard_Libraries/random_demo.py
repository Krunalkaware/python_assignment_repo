import random

print("Random integer from 1 to 100:", random.randint(1, 100))

fruits = ["Apple", "Banana", "Mango", "Orange"]
print("Random fruit:", random.choice(fruits))

random.shuffle(fruits)
print("Shuffled fruits:", fruits)

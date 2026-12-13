
from rectangle import Rectangle

rect = Rectangle(5, 10)

# Test avec un facteur positif
print(rect.aire())

# Test avec un facteur négatif
try:
    rect.aire(-1)
except ValueError as e:
    print(e)


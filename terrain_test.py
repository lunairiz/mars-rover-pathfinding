import numpy as np
import matplotlib.pyplot as plt
from noise import snoise2

height, width = 100, 100
scale = 30.0 #modifies the number of significant peaks/features as a normalization value
octaves = 4 #amount of layered frequencies

terrain = np.zeros((height, width)) #two parentheses show the call of the function and a tuple of the two values

for y in range(height): #y comes first, then x
    for x in range(width):
        terrain[y, x] = snoise2(x / scale, y / scale, octaves = octaves)

terrain += 1 #sets output values to (0,2), to normalize the terrain at 0, since you can't be under the ground
terrain /= 2 #sets output values to (0,1), since we want to work with values <= 1 (makes percenting easier)

plt.imshow(terrain, cmap = 'terrain')
plt.colorbar() #legend for color mapping
plt.savefig('graphs/day2_terrain_test.png')
plt.show()


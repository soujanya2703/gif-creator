print("START")

import imageio.v3 as iio

filenames = ['team-pic1.png', 'team-pic2.png']
images = []

for f in filenames:
    print("Loading:", f)
    images.append(iio.imread(f))

print("Writing GIF...")
iio.imwrite('team.gif', images, duration=500, loop=0)

print("DONE")

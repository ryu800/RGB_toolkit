# idea is to map RGB to a 3D vector (x,y,z) as (R,G,B)
#rgb values should stay bounded within 0 to 255


#importing matplotlib and defining common colours
import matplotlib.pyplot as plt
colours = []
colours_normalised = []
r,g,b = [],[],[]
    
def add_colours(c1,c2): #adds two colours to make a new one
    r = max(0, min(c1[0] + c2[0], 255))
    g = max(0, min(c1[1] + c2[1], 255))
    b = max(0, min(c1[2] + c2[2], 255))
    return (r,g,b)

def fading_colour(c, factor): # brightens or darkens given colour
    r = max(0, int(min(c[0] * factor, 255)))
    g = max(0, int(min(c[1] * factor, 255)))
    b = max(0, int(min(c[2] * factor, 255)))
    return (r,g,b)

def colour_distance(c1,c2): # finds "distance" between colours
    dr = c2[0] - c1[0]
    dg = c2[1] - c1[1]
    db = c2[2] - c1[2]
    d = round(((dr**2 + dg**2 + db**2))**0.5,2)
    return d

for i_r in range(0, 256, 51): # goes through all r g b with a step of 51 units to plot 6 colours per legnth width height
    for i_g in range(0, 256, 51):
        for i_b in range(0, 256, 51):
            r.append(i_r)
            g.append(i_g)
            b.append(i_b)
            colours_normalised.append((i_r/255,i_g/255,i_b/255))

fig = plt.figure()
axes = fig.add_subplot(projection='3d')

axes.scatter(r,g,b, color=colours_normalised, s=50) # has to be color because american app = american conventions
axes.set_xlabel('Red')
axes.set_ylabel('Green')
axes.set_zlabel('Blue')

plt.show()




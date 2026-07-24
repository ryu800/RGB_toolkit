# idea is to map RGB to a 3D vector (x,y,z) as (R,G,B)
#rgb values should stay bounded within 0 to 255
import math
red = (255,0,0)
green = (0,255,0)
blue = (0,0,255)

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

def colour_distance(c1,c2):
    dr = c2[0] - c1[0]
    dg = c2[1] - c1[1]
    db = c2[2] - c1[2]
    d = round(math.sqrt(dr**2 + dg**2 + db**2),2)
    return d



new_colour=add_colours(red, blue)
faded_colour=fading_colour(red,0.25)
length=colour_distance(red,green)
print(length) 

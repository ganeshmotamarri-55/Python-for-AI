location = (17.3850, 78.4867)
rgb_color = (52, 152, 219)

print(location,type(location))
print(rgb_color,type(rgb_color))

single = (42,)
not_tuple = (42)
print(single,type(single))
print(not_tuple,type(not_tuple))
print(rgb_color[-2::1])
print(rgb_color[0:2:1])

latitude, longitude = location
red, green, blue = rgb_color

print(latitude,longitude)

x=10
y=20
print(x,y)

x,y=y,x
print(x,y)

point = (3, 5)
#point[0] = 4
print(point)

point1=list(point)
point1[0]=4
point=tuple(point1)
print(point,type(point))
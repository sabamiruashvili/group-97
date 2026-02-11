from turtle import *

#we want to paint a house


#step 1:draw a square
speed(30)
width(7)
color("purple")

forward(200)
left(90)

forward(200)
left(90)

forward(200)
left(90)

forward(200)
left(90)
#end of square

#drawing a door
begin_fill()
forward(70)
color("green")
left(90)
forward(120)

right(90)
forward(60)

right(90)
forward(120)
end_fill()
penup()

goto(200,200)

pendown()
color("red")
begin_fill()
right(150)
forward(200)

left(120)
forward(200)
end_fill()

penup()

left(30)
forward(25)



left(90)

#drawing a window

begin_fill()


pendown()
color("brown")


forward(60)



right(90)
forward(45)

right(90)
forward(60)


right(90)
forward(45)


end_fill()




begin_fill()

pendown()

color("brown")


end_fill()


#drawing a second window


begin_fill()

penup()

goto(200,200)


left(180)

forward(25)
right(90)
      
color("brown")


pendown()

forward(60)

left(90)
forward(45)

left(90)
forward(60)

left(90)
forward(45)

end_fill()


#coloring a window




begin_fill()



color("brown")

penup()




exitonclick()


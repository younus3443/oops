import math

class Triangle:
    def __init__(self):
        self.points=[]

    def add_point(self,x,y):
        self.points.append((x,y))

    def perimeter(self):
        if len(self.points)!=3:
            raise ValueError("A triangle must have 3 points")
        p1,p2,p3=self.points

        d1=math.dist(p1,p2)
        d2=math.dist(p2,p3)
        d3=math.dist(p3,p1)

        return d1+d2+d3


    def __eq__(self,other):

        return self.points==other.points
    


t1=Triangle()
t1.add_point(0,0)
t1.add_point(0,3)
t1.add_point(4,0)

print(t1.points)
print(t1.perimeter())


t2 = Triangle()
t2.add_point(1, 2)
t2.add_point(2, 1)
t2.add_point(1, 5)

print("t2 points:", t2.points)
print("Perimeter of t2:", t2.perimeter())

print("t1 == t2 ?", t1 == t2)

t3 = Triangle()
t3.add_point(1, 2)
t3.add_point(2, 1)
t3.add_point(1, 5)

print("t3 points:", t3.points)
print("Perimeter of t3:", t3.perimeter())

print("t2 == t3 ?", t1 == t3)
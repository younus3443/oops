class Counter:
    def __init__(self):
        self.value=1

    def incr(self):
        self.value+=1

    def decr(self):
        self.value-=1

    def incrby(self,n):
        self.value+=n

    def decrby(self,n):
        self.value-=n

c1=Counter()

print(c1.value)
c1.incr()
print(c1.value)
c1.decr()
print(c1.value)
c1.incrby(5)
print(c1.value)
c1.decrby(9)
print(c1.value)

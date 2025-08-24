class Cat:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    
    def info(self):
        print(f"I am a cat, my name is {self.name} and my age is {self.age}")
    
    def makesound(self):
        print("meow")

class Dog:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    
    def info(self):
        print(f"I am a dog, my name is {self.name} and my age is {self.age}")
    
    def makesound(self):
        print("bark")

cat=Cat("tom",3)
cat.info()

dog=Dog("dollar",5)
dog.info()

for i in (cat,dog):
    i.makesound()
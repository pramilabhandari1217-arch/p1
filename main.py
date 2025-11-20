
class Dog:
    def __int__(self,name,breed,age):
      self.name = name
      self.breed = breed
      self.age = age

    def brak(self):
      print("woof woff")

    def sleep(self):
      print("ZZZZZZ")    

dog = Dog("pinku","picu",12 )
dog2 = Dog("hunk","nacyy",5)
print(dog.name)
dog.bark()
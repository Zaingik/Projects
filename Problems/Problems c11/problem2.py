class Animals:
    pass
class Pets(Animals):
    pass
class Dog(Pets):

    @staticmethod
    def bark():
        print("Bow bow")

a = Dog
Dog.bark()
a.bark()
from random import randint
class Train:
    def __init__(self, trainno ,fro ,to):
        self.trainno=trainno
        self.fro=fro
        self.to=to
    def book(slf): # No change
        print(f"Train is booked in train no : {slf.trainno} from {slf.fro} to {slf.to}")
    def getstatus(self):
        print(f"Train of {self.trainno} is running on time")
    def fare(self):
        print(f"Train fare of train {self.trainno} from {self.fro} to {self.to} is {randint(1000 , 5000)}")

no = randint (1879 , 43875)
fro=input("Enter from where you travel = ")
to=input("Enter upto where you travel = ")
t=Train(no,fro,to)
Train.book(t)
Train.getstatus(t)
Train.fare(t)
from typing import List , Tuple , Dict , Union
numbers : List[int]=[1 , 2 , 3 , 4 , 5]
person : Tuple[str , int] = ("Alice" , 45)
scores : Dict[str , int] = {"Zain" : 80 , "Ali" : 30}
identifier : Union[int , str] = "12IDEE"
identifier : Union[int , str] = 1236
a : int = 5
b : int = 6
name : str = "Zain"

def sum(a : int , b : int) -> int:
    return(a+b)
sum(5 , 6)

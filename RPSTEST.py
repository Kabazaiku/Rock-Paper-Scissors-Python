import random

def oppspick():
    x=random.randint(1,3)
    if x==1:
        return "Scissors"
    elif x==2:
        return "Rock"
    else:
        return "Paper"
    
def mypick():
    kel=input("What is your pick?")
    return kel.strip().lower()

def RPS():
    check={'rock':0,'paper':1,'scissors':2}
    opps=oppspick().lower()
    mine=mypick().strip().lower()
    sorter=[check[opps],check[mine]]
    sorty=sorted(sorter,reverse=True)
    print(sorty)
    if check[opps] - check[mine] == -2 or check[opps] - check[mine] == 2:
        print(f"Winner is {sorty[1]} {list(check.keys())[sorty[1]]}")
    elif check[opps] == check[mine]:
        print("It's a draw")
    else:
        print(f"Winner is {sorty[0]} {list(check.keys())[sorty[0]]}")   
    print(f"You pick {mine} while the opponent picked {opps}")
    return(RPS())

RPS()







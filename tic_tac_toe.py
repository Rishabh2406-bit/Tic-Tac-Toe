def display(X,O):
    zero='X'if X[0]==1 else('O'if O[0]==1 else 0)
    one='X'if X[1]==1 else('O'if O[1]==1 else 1)
    two='X'if X[2]==1 else('O'if O[2]==1 else 2)
    three='X'if X[3]==1 else('O'if O[3]==1 else 3)
    four='X'if X[4]==1 else('O'if O[4]==1 else 4)
    five='X'if X[5]==1 else('O'if O[5]==1 else 5)
    six='X'if X[6]==1 else('O'if O[6]==1 else 6)
    seven='X'if X[7]==1 else('O'if O[7]==1 else 7)
    eight='X'if X[8]==1 else('O'if O[8]==1 else 8)
    print(f"{zero} | {one} | {two}")
    print(f"---------")
    print(f"{three} | {four} | {five}")
    print(f"---------")
    print(f"{six} | {seven} | {eight}")


def Winner(x,o):
    wins=[[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]
    for el in wins:
        if x[el[0]]+x[el[1]]+x[el[2]]==3:
            display(x,o)
            print("X wins")
            return 1
        if o[el[0]]+o[el[1]]+o[el[2]]==3:
            display(x,o)
            print("O wins")
            return 1
        if sum(x)+sum(o)==9:
            return -1
if __name__=="__main__":
    xState=[0,0,0,0,0,0,0,0,0]
    oState=[0,0,0,0,0,0,0,0,0]
    turn=1
    print("Welcome to Tic Tak Toe")
    while True:
        display(xState,oState)
        if turn==1:
            print("X's turns")
            choice=int(input("Enter the index:"))
            if (xState[choice]==0 and oState[choice]==0) and 0<=choice<9:
                xState[choice]=1
            else:
                print("Space already occupied")
                continue
            turn=1-turn
        else:
            print("O's turns")
            choice=int(input("Enter the index:"))
            if (xState[choice]==0 and oState[choice]==0) and 0<=choice<9:
                oState[choice]=1
            else:
                print("Space already occupied")
                continue
            turn=1-turn
        winner=Winner(xState,oState)
        if winner==-1:
            print("Draw \n Game Over")
            break
        if winner==1:
            print("Game Over")
            break

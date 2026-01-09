import re

def f(mnumbers:list):
    pattern=r'^(\+|\-)?[1-7a-dA-D]+$'
    temp=[]
    for x in mnumbers:
        if re.fullmatch(pattern,x):
            temp.append(x)
    return len(temp)


if __name__=='__main__':
    print(f(["A15","-31","7abC","+D1","-g4"]))
    print(f(["A05","-3+1","7ab8C","+Bb7","-22c55"]))
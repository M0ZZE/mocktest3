
def f(fnc, prods):
    temp=""
    for x in prods:
        temp+=','.join(map(str,(fnc, x)))
    return temp

if __name__=='__main__':
    prods = ["water","cheese","tomato"]
    fnc1 = lambda x: "id:"+x[:2]
    print(f(fnc1,prods))
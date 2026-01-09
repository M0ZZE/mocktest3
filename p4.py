def f(fnc, res):
    res=list(filter(fnc,res))
    min_temp=res[0]
    max_temp=0
    for x in res:
        if x > max_temp:
            max_temp=x
        if x< min_temp:
            min_temp=x
    return max_temp-min_temp



if __name__=='__main__':
    res=[95,90,20,50,70]
    fnc1= lambda x:x>50
    print(f(fnc1,res))
    fnc2=lambda x:x>30 and x<90
    print(f(fnc2,res))
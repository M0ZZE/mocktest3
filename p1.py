def f(word:str):
    temp=''
    result=[]
    for i in range(0,len(word)):
        temp=word.replace(word[i],word[i].upper())
        result.append(temp)
    result='-'.join(map(str,result))
    return result



if __name__ == "__main__":
    print(f("water"))
    print(f("a"))
    print(f(""))
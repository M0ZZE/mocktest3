class C:
    def __init__(self,first_name, last_name, age):
        self.first_name=first_name
        self.last_name=last_name
        self.age=age
    def __str__(self):
        if self.age>=18:
            return ''.join(map(str,[self.first_name[0], self.last_name[0], self.age])).upper()
        return ''.join(map(str,[self.first_name[0], self.last_name[0], self.age])).lower()

if __name__=="__main__":
    print(C("John","May",21))
    print(C("Anna","Brown",17))
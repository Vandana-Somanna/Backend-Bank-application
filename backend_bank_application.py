class bank():
    IFSC="ABCD123"
    B_loc="BASAVANAGARA"
    B_NAME="SBI"
    def __init__(self,name,phno,acno,place,password,bal):
        self.name=name
        self.phno=phno
        self.acno=acno
        self.place=place
        self.password=password
        self.bal=bal
    def checkbal(self):
        count=3
        while count>0:
            if self.getpin()==self.password:
                print(self.bal)
                break
            else:
                count-=1
                print(f"number of attempts left={count}")
        else:
            print("try again after 24hrs")

    def deposit(self):
        count=3
        while count>0:
            if self.getpin()==self.password:
                amt=int(input("enter deposit money:"))
                if amt%100==0 and 100<=amt<=50000:
                    self.bal+=amt
                    print(self.bal)
                    break
                else:
                    print("enter valid amt")
            else:
                count-=1
                print(f"WRONG PIN!\nnumber of attempts left={count}")
        else:
            print("try again after 24hrs")

    def withdrawl(self):
        count=3
        while count>0:
            if self.getpin()==self.password:
                amt=int(input("enter withdrawl money:"))
                if amt%100==0 and 100<=amt<=50000:
                    self.bal-=(amt)
                    print(self.bal)
                    break
                else:
                    print("enter valid amt")
            else:
                count-=1
                print(f"WRONG PIN!\nnumber of attempts left={count}")
        else:
            print("try again after 24hrs")

    @classmethod
    def getpin(self):
        pin=input("enter pin:")
        return pin

obj=bank("vandu","8080","8765","basavanagar","1234",10000)
# obj.deposit()
obj.withdrawl()
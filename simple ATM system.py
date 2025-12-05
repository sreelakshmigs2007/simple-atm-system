#ATM system
balance=10000
while True :
    print ("1.CHECK BALANCE 2.DEPOSIT 3.WITHDRAW 4.EXIT")
    ch=int(input('enter your choice'))
    if ch==1:
        print('available balace ;',balance,'Rs.')
    elif ch==2:
        dep=int(input('amount to be deposited'))
        balance+=dep
        print(dep,'has been deposited succesfully')
        print('available balance :',balance,'Rs')
    elif ch==3:
        wit=float(input('amount to be withdrawn'))
        balance-=wit
        print(wit,'has been withdrawn successfully')
        print('available balace :',balance,'Rs.')
    elif ch==4:
        break
    else:
        print('INVALID CHOICE')

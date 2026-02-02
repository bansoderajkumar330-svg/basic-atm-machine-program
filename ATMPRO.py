money_in_account=10000
print("insert your card")


password=(input("ENTER YOUR PASSWORD:"))
if password=="1234":
    print("CORRECT PASSWORD")

    print("1.withdrawl") 
    
    print("2.deposit")

    choice=input("ENTER YOUR CHOICE (1\2)")
    if choice=="1":
    
        withdrawl=int(input ('ENTER A AMOUNT:'))
        if withdrawl<=0:
            print("INVALID AMMOUNT")

    
        elif withdrawl>money_in_account:

            print("BALANCE INSUFFICIANT")

        elif withdrawl % 100 !=0:
            print("ENTER AMOUNT MULTIPLE OF 100")

        else:
            remainingamount=money_in_account-withdrawl
            print("WITHDRAWL SUCCESSFUL") 
            print("REMAINING AMOUNT IS:",remainingamount)    
            slip=input("DO YOU WANT BALANCE SLIP::")

            if slip==("yes"):
                print("BALANCE DIDUCTED:",withdrawl)
                print("AVAILABLE BALANCE IN YOUR ACCOUNT IS:",remainingamount)
                print("HAVE A GREAT DAY!!")
                print("TAKE YOUR CARD")
            else:
                print('THANK U ! VISIT AGAIN')
                print("COLLECT YOUR CARD")

    elif choice=="2":
        deposit=int(input("ENTER A AMOUNT YOU WANT TO DEPOSIT:"))
        if deposit<=0:
            print("INVALID AMOUNT!")

        else:
            money_in_account+=deposit
            print("AMOUNT DEPOSIT SUCCESSFUL!") 
            print("CURRENT BALANCE IN YOUR ACCOUNT IS :",money_in_account)   
            slip=input("DO YOU WANT SLIP")
            
            if slip==("yes"):
                print("you deposit money",deposit)
                print("money in your account is:",money_in_account)
            
            print("COLLECT YOUR CARD")
            print("DONT SHARE YOUR PASSWORD WITH ANYBODY")
    
    else:
       print("WRONG CHOICE")               
else:
    print("WRONG PASSWORD")     
    print("COLLECT YOUR CARD")      
    
            

        























































































































































































































































































#first define the table struture

# users={
#     account1:{
#         'name':Username,
#         'email':Email,
#         'password':password,
#         'balance':Balance
#     },
#     account2:{
#         'name':Username,
#         'email':Email,
#         'password':password,
#         'balance':Balance
#     }
# }

users={
    1234:{
        'name':'goutham',
        'email':'gouthamab3@gmail.com',
        'password':'1234',
        'balance':10000
    },
    1235:{
        'name':'babu',
        'email':'babu@gmail.com',
        'password':'1235',
        'balance':5000
    }
}

##required services
#register function
def register(username:str,email:str,password:str,initial_deposit:int=0)->str:
    print("user in register page")
    pass


def login(account:int,password:str)->bool:
    print("User in login page")
    return True
    pass


#balance
def balance(account:int)->str:
    pass


#withdraw function
def withdraw(account:int,withdraw_amount:int)->str:
    print("User in withdraw page")
    pass

#deposite
def deposite(account:int,deposite_amount:int)->str:
    print("User in deposite page")
    pass

#transfer
def transfer(from_account:int,to_account:int,transfer_amount:int)->str:
    print("User in transfer page")
    pass

#ministatement
def ministatement(sccount:int)->str:
    print("User in ministatement page")
    pass

#logout
def logout(account:int)->str:
    print("thank you, See you again ")
    pass
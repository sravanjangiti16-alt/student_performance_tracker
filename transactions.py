from accounts import credit_amount, get_balance, withdraw_amount, trasact_amount
 
 
def main():
    print('#' * 50)
    print('Welcome to MET Bank')
    print('#' * 50)
    print('''
        1. Know Your balance
        2. Withdraw Amount
        3. Credit Amount
        4. Transactions
        5. Exit
    ''')
 
    while True:
        choice = int(input('Enter choice:'))
        if choice == 5:
            break
        elif choice == 1:
            acc = int(input('Enter account number:'))
            balance = get_balance(acc)
            print('Your balance is:' + str(balance))
        elif choice == 2:
            acc = int(input('Enter Acc no:'))
            amount = int(input('Enter Amount to withdraw:'))
            withdraw_amount(acc, amount)
        elif choice == 3:
            acc = int(input('Enter Acc no:'))
            amount = int(input('Enter Amount to Credit:'))
            credit_amount(acc, amount)
        elif choice == 4:
            s_acc = int(input('Enter Sender Account:'))
            r_acc = int(input('Enter Receiver Account:'))
            amount = int(input('Amount to transfer:'))
            trasact_amount(s_acc, r_acc, amount)
 
 
 
 
if __name__ == "__main__":
    main()
 
 
 
 
 
 
 
accounts = [
    {
        'account_no': 10,
        'balance': 2000,
        'name': 'John Doe'
    },
    {
        'account_no': 11,
        'balance': 1500,
        'name': 'Mike Doe'
    }
]
 
 
def get_balance(account_num):
    for i in accounts:
        if i['account_no'] == account_num:
            return i['balance']
        
def withdraw_amount(account_no, amount):
    for i in accounts:
        if i['account_no'] == account_no:
            if amount < i['balance']:
                i['balance'] -= amount
                print('Withdrawn successfully')
            else:
                print('Insufficient balance')
 
    
def credit_amount(account_no, amount):
    for i in accounts:
        if i['account_no'] == account_no:
                i['balance'] += amount
                print('Credited successfully')
 
def trasact_amount(s_acc, r_acc, amount):
    
    for i in accounts:
        if i['account_no'] == s_acc:
            if i['balance'] > amount:
                i['balance'] -= amount
            else:
                print('Sender doesnt have enough balance')
 
    for i in accounts:
        if i['account_no'] == r_acc:
            i['balance'] += amount  
            print('Transfer success')
 
 
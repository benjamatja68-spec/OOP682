from models.person import bankaccount

my_account = BankAccount(1000)
your_account = BankAccount(500)

our_account = my_account + your_account
#ur_account = my_account -your_account
our_account-= your_account
print(our_account)
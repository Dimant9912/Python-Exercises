'''
Συμπληρώστε τη συνάρτηση squares, η οποία δέχεται μία λίστα list_ ως όρισμα, ώστε να επιστρέφει 
μία λίστα με τετράγωνα της αρχικής λίστας.
list_=[1,2,3,4]
list2 = squares(list_)
print(list2)       #--> [1,4,9,16]
'''
def squares(list_):
  ___________________________
  ___________________________
  ___________________________

list_=[1,2,3,4]
list2 = squares(list_)
print(list2)       #--> [1,4,9,16]

'''
Κατασκευάστε μία κλάση BankAccount η οποία δέχεται ως μοναδικό της όρισμα μία μεταβλητή balance για 
το ποσό που έχει μέσα ο λογαριασμός.
Η κλάση πρέπει να περιέχει 3 μεθόδους:
* deposit(amount): η οποία προσθέτει χρήματα στο λογαριασμό
* withdraw(amount): η οποία αφαιρεί χρήματα από τον λογαριασμό εφόσον υπάρχουν αρκετά χρήματα, εάν δεν υπάρχουν εκτυπώνει σφάλμα
* get_balance: επιστρέφει τα χρήματα που έχει μέσα ο λογαριασμός αυτή τη στιγμή

account = BankAccount(100)
account.deposit(50)
account.withdraw(100)
account.withdraw(100)       #Prints 'Insufficient funds'
print(account.get_balance())    #Outputs 50
'''

class BankAccount:
  def __init__(self, balance):
    ___________________________
  
  def deposit(self, amount):
    ___________________________
  
  def withdraw(self, amount):
    ___________________________
    ___________________________
    ___________________________
    ___________________________
  
  def get_balance(self):
    ___________________________

account = BankAccount(100)
account.deposit(50)
account.withdraw(100)
account.withdraw(100)       #Prints 'Insufficient funds'
print(account.get_balance())    #Outputs 50

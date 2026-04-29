""" medication.py
contains the medication class 
"""


class Medication():
    def __init__(self, name, amount_in_stock):
        """Initialize a medication instance
        
        Args:
            name (str): the name of the medication
            amount_in_stock (int): how much of this medication is in stock
        """
        self.name = name
        self.amountInStock = amount_in_stock
        self._observers = []

    def attach(self, observer):
        """adds the observer"""
        self._observers.append(observer)


    def detach(self, observer):
        """removes from the observer"""
        self._observers.remove(observer)

    def notify(self):
        """notifies the observer"""
        for observer in self._observers:
            observer.update()

    def restock(self, amount):
        """Adds the number of stocks

        Args:
            amount (int): The amount to increase the stock by
        """
        self.amountInStock += amount
        self.notify()

    
    def reduce_stock(self, amount):
        """Subtracts the number of stocks

        Args:
            amount (int): the amount ot decrease the stock by
        """
        self.amountInStock -= amount
        self.notify()


    def has_enough_stock(self, dosage):        
        """ Checks if there is enough stock for the given dosage.   
        Args:
            dosage (int): The dosage to be checked.
            
        returns (bool):
          True or False
        """
        return self.amountInStock >= dosage
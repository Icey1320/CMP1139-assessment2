""" owner.py
Contains the Owner class
"""
from pet import Pet
import utils

class Owner:
    """ Owners have a name and a list of pets  """
    def __init__(self, name):
        """Initializes a new Owner instance with an empty list of pets
        
        Args
        name (str): Name of the owner 
        """
        self.name = name
        self.pets = []

    def add_pet(self, name, species):
        """Creates a new pet and assign it to this owner
        
        Args:
            name (str): name of pet
            species(str): species of pet
        """
        self.pets.append(Pet(name, self, species))

    
    def find_pet(self, name):
        return utils.find_by_name(name, self.pets)
""" VeterinaryPractice.py
Contains the VeterinaryPractice class
"""
from medication import Medication
from owner import Owner
import utils

class VeterinaryPractice:
    """ Holds the data required for the Veterinary Practice application and allows:
        - pets to be registered
        - appointments for pets to be created and attended
        - medications to be stocked
        - prescriptions to be created, prepared and collected.

        Note, in a real systems, use data storage rather than a set of arrays and an MVC architecture.
    """

    def __init__(self):
        """ initialise empty arrays to store the VeterinaryPractice data """
        self.owners = []
        self.medications = []
        self.prescriptions = []
        self.appointments = []

    def register_pet(self, pet_name, owner_name, species):
        """ Registers a pet with the vets. 
        If the owner does not exist, a new owner is created.
        
        Args:
            pet_name (str): The name of the pet
            owner_name (str): The name of a new or existing owner
            species (str): The pet's species
        """
        owner = self.find_owner(owner_name)
        if not owner:
            owner = Owner(owner_name)
            self.owners.append(owner)

        owner.add_pet(pet_name, species)

    def create_appointment(self, appointment):
        """ Adds the appointment and returns the appointment ID (the ID is list index)"""
        self.appointments.append(appointment)

        return len(self.appointments) - 1

    def attend_appointment(self, appointment_id):
        """ Marks an appointment as attended and record any associatied notes

        Args:
            appointment_id (int): The list index of the appointment

        Returns:
            str: The notes made during the appointment or an error message if the operation fails
        """
        appointment = self.find_appointment(appointment_id)
        if appointment:
            appointment.attend_appointment()
            return appointment.get_notes()
        else:
            return "Unrecognized appointment ID"
     

    def stock_medication(self, medication_name, amount):
        """ Retrive a medcation by name, or creates it if it does not already exist
            Updates the amount of mediation that is in stock.
            
        Args:
            medication_name(str): The name of the medication to be created/updated.
            amount(int): The amount to increase the stock by.
        """
        medication = self.find_medication(medication_name)
        if medication: # medication exists
            medication.restock(amount)
        else: # medication does not exist
            medication = Medication(medication_name, amount)
            self.medications.append(medication)

    def create_prescription(self, pet, medication, dosage):
        """ Create a prescription for a given pet.
        
        Args:
             pet (Pet): The pet receiving the prescription
             medication (Medication): The medication to be prescribed
             dosage (int): The amount of medication to administer

        Returns:
            int:returns the prescription ID (the ID is list index)
        """
        prescription = pet.create_prescription(medication, dosage)
        medication.attach(prescription)
        self.prescriptions.append(prescription)

        return len(self.prescriptions) - 1    
        
    def prepare_prescription_for_collection(self, prescription_id):
        """ Attempts to change the prescription status from being prepared to ready for collection
        
        Args:
            prescription_id (int): The ID of the prescription to be prepared/updated.
             
        Returns:  
            str: A message indicating the result of the operation.
        """
        prescription = self.find_prescription(prescription_id)
        if prescription:
            if prescription.prepare_for_collection():     
                return "Prescription prepared"
            return "Prescription is not ready for preparation"
        else:
            return "Unrecognized prescription ID"
        
    
    def collect_prescription(self, prescription_id):
        """ Updates a prescription's status from 'ready for collections' to 'collected'

        Args:
            prescription_id: The ID of the prescription to be collected

        Returns:
            str: A message indicating the result of the operation
        """
        prescription = self.find_prescription(prescription_id)
        if prescription:
            if prescription.collect():
                return "Prescription collected"
            return "Prescription is not ready for collection"
        else:
            return "Unrecognized prescription ID"
    

    #===================================
    # Basic access methods

    def has_owners(self):
        return len(self.owners) > 0
    
    def has_medications(self):
        return len(self.medications) > 0
    
    def has_prescriptions(self):
        return len(self.prescriptions) > 0

    def find_owner(self, name):
        return utils.find_by_name(name, self.owners)
        
    def find_medication(self, name):
        return utils.find_by_name(name, self.medications) 
    
    def find_prescription(self, id):
        if id < len(self.prescriptions):
            return self.prescriptions[id]
        return None
    
    def find_appointment(self, id):
        if id < len(self.appointments):
            return self.appointments[id]
        return None
    

# EOF    
#------
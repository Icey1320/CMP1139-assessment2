"""prescription.py
Contains the Prescription class and the PrescriptionStatus enum.
"""
from enum import Enum

class PrescriptionStatus(Enum):
    """ Used to track the status of the prescription  """
    PREPARING_ORDER = 1 # if the medication is in stock, the pharmacist needs to prepare the medication before it can be COLLECTED.
    READY_FOR_COLLECTION = 2 # after the pharmacist has prepared the medication, it becomes ready for collection.
    OUT_OF_STOCK = 3 # when the medication is restocked, the status should become PREPARING_ORDERED 
    COLLECTED = 4 # end status: the medication has been COLLECTED.

class Prescription():
    """
    When the prescription is created:
        If enough medication is in stock, the prescription status is PREPARING_ORDER.
        If there isn't enough medication in stock, the status is OUT_OF_STOCK. 
        Currently this state is only set when the prescription is created
        YOUR TASK: Automatically update the status to PREPARING_ORDER or OUT_OF_STOCK when the medication stock level changes.              
    Once the prescription is prepared, its status becomes READY_FOR_COLLECTION.
    Once the prescription is COLLECTED, its status becomes COLLECTED (and no further action is needed).
    """

    def __init__(self, pet, medication, dosage):
        """ Initialize a new Prescription instance
        
        Args:
             pet (Pet): The pet the prescription is for
             medication (Medication): The medication to be prescriped
             dosage (int): The amount of medication to be prescriped
        """
        self.pet = pet
        self.medication = medication
        self.dosage = dosage
        
        self.prepare_or_wait_for_stock()

    
    def update(self):
        """updates the prescription status"""
        self.prepare_or_wait_for_stock()


    def prepare_or_wait_for_stock(self):
        """ Checks if there is sufficient medication is stock to fulfill this prescription"""
        if self.medication.has_enough_stock(self.dosage):
            self.status = PrescriptionStatus.PREPARING_ORDER
        else:
            self.status = PrescriptionStatus.OUT_OF_STOCK

    def prepare_for_collection(self):
        """ If the status is PREPARING_ORDER, the order becomes READY_FOR_COLLECTION

        Returns:
            bool: True if the order becomes ready for collection; otherwise, False
        """
        if self.status == PrescriptionStatus.PREPARING_ORDER:
            self.medication.reduce_stock(self.dosage)
            self.status = PrescriptionStatus.READY_FOR_COLLECTION
            return True
        else:
            return False
            
    def collect(self):
        """ If the status is READY_FOR_COLLECTION, the order becomes COLLECTED

        Returns:
            bool: True if the order is COLLECTED; otherwise, False
        """
        if self.status == PrescriptionStatus.READY_FOR_COLLECTION:
            self.status = PrescriptionStatus.COLLECTED
            self.medication.detach(self)
            return True
        else:
            return False
#EOF
#----
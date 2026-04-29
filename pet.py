from prescription import Prescription

class Pet:
    def __init__(self, name, owner, species):
        """initialise variables and empty arrays to store Pet data
        
        Args:
            name (str): Name of the pet
            owner (str): Name of the owner
            species (str): the pet's species
         """
        self.name = name
        self.owner = owner
        self.species = species

        self.appointments = []
        self.vaccinations = []
        self.prescriptions = []

    def create_prescription(self, medication, dosage):
        """Creates a prescription for a pet.
        Args:
            medication (str): Name of the medication
            dosage (int): The amount of dosage to be given
        
        Returns:
            prescription(Prescription): The prescription to be given and what dosage
        """
        prescription = Prescription(self, medication, dosage)
        self.prescriptions.append( prescription )
        return prescription
    
    def add_vaccination(self, vaccination):
        self.vaccinations.append(vaccination)

    def add_appointment(self, appointment):
        self.appointments.append(appointment)
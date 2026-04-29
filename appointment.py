""" appointment.py
"""
class Appointment:
    """
    Stores the appointment details. Allows notes to be entered when the appointment is attended."""

    def __init__(self, pet, time):
        """Initiazlie a new Appointment instance
        
        Args:
            pet (Pet): the pet the appointment is for
            time (str): A string containing the date/time of the appointment
        """
        self.pet = pet
        pet.add_appointment(self)
        self.time = time

        # notes will be added when the appointment is attended
        self.notes = []

    def attend_appointment(self):
        """Prompt the user to enter the pet's weight and health notes."""

        print("Enter pet weight: ")
        note = input()
        self.notes.append(f"weight= {note}")

        print("Enter health notes: ")
        note = input()        
        self.notes.append(note)
        print("")

    #---
    # getters

    def get_pet(self):
        return self.pet
    
    def get_notes(self):
        return self.notes
    
class VaccinationAppointment(Appointment):
    def __init__(self, decorated_appointment, vaccinations):
        self._decorated_appointment = decorated_appointment
        self.vaccinations = vaccinations

    def attend_appointment(self):
        return self._decorated_appointment.attend_appointment()

class SurgeryAppointment(Appointment):
    def __init__(self, decorated_appointment):
        self._decorated_appointment = decorated_appointment

    def attend_appointment(self):
        return self._decorated_appointment.attend_appointment()
# EOF
#----
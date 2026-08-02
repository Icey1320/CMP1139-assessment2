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

    def add_notes(self, note):
        return self.notes.append(note)

class AppointmentDecorator(Appointment):

    """Base class for the decorator class"""
    def get_notes(self):
        return self._decorated_appointment.get_notes()

    def add_notes(self, note):
        return self._decorated_appointment.add_notes(note)

    
class VaccinationAppointment(AppointmentDecorator):
    """ """
    def __init__(self, decorated_appointment):
        """ Initiazlie a new Vaccination Appointment
        
        Args:
            _decorated_appointment: Contains the an appointment or sub class of appointment instance.
        """
        self._decorated_appointment = decorated_appointment

    def attend_appointment(self):
        """Prompt the user to enter which vaccinations to give."""
        self._decorated_appointment.attend_appointment()

        print("Give a list of vaccinations you want to do(example: vaccine1 vaccine2): ")
        vaccinations = input()
        self.add_notes(f"vaccination = {vaccinations}")


class SurgeryAppointment(AppointmentDecorator):
    def __init__(self, decorated_appointment):
        self._decorated_appointment = decorated_appointment

    def attend_appointment(self):
        """Prompt the user to enter the Surgery notes."""
        self._decorated_appointment.attend_appointment()

        print("Enter surgery notes: ")

        surgery_notes = input()
        self.add_notes(f"surgery notes = {surgery_notes}")

        
# EOF
#----
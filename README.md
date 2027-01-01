# Veterinary Practice Application

A command-line application for managing a veterinary practice, written in Python for CMP1139 Assessment 2. It registers pets, books appointments, tracks medication stock and handles prescriptions, and demonstrates the **Observer** and **Decorator** design patterns.

## Features

- Register pets and their owners
- Book appointments, optionally including a vaccination, surgery or both
- Attend appointments and record weight, health, vaccination and surgery notes
- Stock and restock medications
- Create, prepare and collect prescriptions
- Update prescription status automatically when stock levels change

## Requirements

- Python 3.10 or later (the menu uses `match`)
- `pytest`, for running the tests only

## Getting started

```bash
git clone https://github.com/Icey1320/CMP1139-assessment2.git
cd CMP1139-assessment2
python main.py
```

## Usage

| Option | Action | You will be asked for |
|---|---|---|
| 1 | Register a pet | Owner name, pet name, species |
| 2 | Book an appointment | Owner, pet, date/time, vaccination (y/n), surgery (y/n) |
| 3 | Attend an appointment | Appointment ID, then the notes |
| 4 | Stock or restock a medication | Medication name, amount |
| 5 | Create a prescription | Owner, pet, medication, dosage |
| 6 | Prepare a prescription | Prescription ID |
| 7 | Collect a prescription | Prescription ID |
| 8 | Exit | |

Appointment and prescription IDs start at 0. Names are case-sensitive, and only a lowercase `y` counts as yes. Data is held in memory, so it is lost when you exit.

## Prescription lifecycle

```
OUT_OF_STOCK <--> PREPARING_ORDER --> READY_FOR_COLLECTION --> COLLECTED
      (stock changes)             (prepare)               (collect)
```

Preparing a prescription deducts the dosage from stock.

## Design patterns

**Observer.** `Medication` is the subject and each `Prescription` is an observer. Restocking or reducing stock calls `update()` on every attached prescription, which rechecks whether there is enough. A prescription is detached once collected.

**Decorator.** `VaccinationAppointment` and `SurgeryAppointment` wrap an `Appointment` and add their own prompt after the wrapped one runs. They can be stacked, giving notes such as:

```
['weight= 4.2', 'ok', 'vaccination = rabies', 'surgery notes = stitches']
```

## Project structure

| File | Contents |
|---|---|
| `main.py` | Menu and user input (`UserInterface`) |
| `VeterinaryPractice.py` | Core logic and data lists |
| `owner.py`, `pet.py` | `Owner` and `Pet` |
| `appointment.py` | `Appointment` and its decorators |
| `medication.py` | `Medication` (observer subject) |
| `prescription.py` | `Prescription` and `PrescriptionStatus` |
| `utils.py` | Name lookup helper |
| `test_application.py` | pytest tests |

## Testing

```bash
pip install pytest
pytest
```

A GitHub Actions workflow runs flake8 and pytest on pushes and pull requests to `main`.

## Known limitations

- A prescription that is ready but not yet collected can revert to `PREPARING_ORDER` or `OUT_OF_STOCK` when stock changes. Preparing it again would deduct stock twice.
- Non-numeric input where a number is expected crashes the program.
- Negative IDs and negative stock or dosage amounts are not rejected.
- Entering an unknown owner, pet or medication name repeats the prompt with no way to cancel.
- An appointment can be attended more than once, which duplicates notes.
- `get_pet()` fails on a decorated appointment.
- Vaccinations are saved in appointment notes, not in the pet's `vaccinations` list.
- The tests do not cover the appointment decorators.

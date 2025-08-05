import pandas as pd
from june.demography import Demography
from june.geography import Area, Geography


# Cargar el fichero de pacientes
patient_data = pd.read_csv("patients_data.csv")


class CustomGeography(Geography):
    def __init__(self, patient_data):
        super().__init__()
        self.areas = []
        # Crear áreas basadas en la localización de los pacientes
        locations = patient_data['location'].unique()
        for loc in locations:
            self.areas.append(Area(name=loc))


class CustomDemography(Demography):
    @classmethod
    def from_patient_data(cls, patient_data):
        demography = cls()
        demography.age_distribution = patient_data['age'].tolist()
        demography.sex_distribution = patient_data['sex'].tolist()
        demography.comorbidity_distribution = patient_data['comorbidities'].value_counts(normalize=True).to_dict()
        return demography
#5. hospital_management.py

def search_by_disease(patients, disease):
    result = []
    for patient in patients:
        if patient["Disease"].lower() == disease.lower():
            result.append(patient["Name"])
    return result


if __name__ == "__main__":
    patients = [
        {"Name": "Alice", "Age": 30, "Disease": "Flu"},
        {"Name": "Bob", "Age": 45, "Disease": "Diabetes"},
        {"Name": "Charlie", "Age": 35, "Disease": "Flu"}
    ]

    disease = "Flu"
    matched_patients = search_by_disease(patients, disease)

    if matched_patients:
        print(f"Patients with {disease}: {matched_patients}")
    else:
        print("No patients found.")

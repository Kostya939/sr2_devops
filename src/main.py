from __future__ import annotations
from datetime import date
from models import Student, RealPerformance, DesiredPerformance, StudentData
from src.data_savers import JSONSaver, XMLSaver, CSVSaver

def create_sample_student() -> StudentData:
    student = Student(last_name="Ivanov", first_name="Ivan", patronymic="Ivanovich", group="IPD11", dob=date(2002, 5, 17), address="Kyiv")
    subjects = ["Math", "Physics", "Programming"]
    scores = [4.0, 3.5, 5.0]
    desired_scores = [5.0, 4.5, 5.0]
    real = RealPerformance(subjects=subjects, scores=scores)
    desired = DesiredPerformance(subjects=subjects, desired_scores=desired_scores, forced_desired_average=None)
    sd = StudentData(student=student, real_perf=real, desired_perf=desired)
    return sd

def main():
    sd = create_sample_student()
    data = sd.as_dict()
    base = sd.filename_base(job_number="PR5")

    json_path = JSONSaver().save(data, base)
    xml_path = XMLSaver().save(data, base)
    csv_path = CSVSaver().save(data, base)

    print("Saved files:")
    print(json_path)
    print(xml_path)
    print(csv_path)

if __name__ == "__main__":
    main()



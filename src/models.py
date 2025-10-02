from __future__ import annotations
from abc import ABC, abstractmethod
from typing import List, Dict, Any
from statistics import mean
from datetime import date


class Student:
    def __init__(self, last_name: str, first_name: str, patronymic: str, group: str,
                 dob: date | None = None, address: str | None = None):
        self._last_name = last_name
        self._first_name = first_name
        self._patronymic = patronymic
        self._group = group
        self._dob = dob
        self._address = address

    # Геттери
    @property
    def last_name(self) -> str:
        return self._last_name

    @property
    def first_name(self) -> str:
        return self._first_name

    @property
    def patronymic(self) -> str:
        return self._patronymic

    @property
    def group(self) -> str:
        return self._group

    @property
    def dob(self) -> str | None:
        return self._dob.isoformat() if self._dob else None

    @property
    def address(self) -> str | None:
        return self._address

    # Сеттери (як приклад — можна додати валідацію)
    @last_name.setter
    def last_name(self, value: str) -> None:
        self._last_name = value

    @first_name.setter
    def first_name(self, value: str) -> None:
        self._first_name = value

    @patronymic.setter
    def patronymic(self, value: str) -> None:
        self._patronymic = value

    @group.setter
    def group(self, value: str) -> None:
        self._group = value

    def full_name(self) -> str:
        return f"{self._last_name} {self._first_name} {self._patronymic}"


class Performance(ABC):
    def __init__(self, subjects: List[str], scores: List[float]):
        if len(subjects) != len(scores):
            raise ValueError("subjects and scores must have same length")
        self._subjects = subjects
        self._scores = scores

    @property
    def subjects(self) -> List[str]:
        return self._subjects

    @property
    def scores(self) -> List[float]:
        return self._scores

    @abstractmethod
    def average_score(self) -> float:
        raise NotImplementedError


class RealPerformance(Performance):
    def average_score(self) -> float:
        return mean(self._scores) if self._scores else 0.0


class DesiredPerformance(Performance):
    def __init__(self, subjects: List[str], desired_scores: List[float], forced_desired_average: float | None = None):
        super().__init__(subjects, desired_scores)
        self._forced_desired_average = forced_desired_average

    def average_score(self) -> float:
        if self._forced_desired_average is not None:
            return float(self._forced_desired_average)
        return mean(self._scores) if self._scores else 0.0


class StudentData:
    def __init__(self, student: Student,
                 real_perf: RealPerformance,
                 desired_perf: DesiredPerformance | None = None):
        self._student = student
        self._real_perf = real_perf
        self._desired_perf = desired_perf

    def as_dict(self) -> Dict[str, Any]:
        data = {
            "student": {
                "full_name": self._student.full_name(),
                "last_name": self._student.last_name,
                "first_name": self._student.first_name,
                "patronymic": self._student.patronymic,
                "group": self._student.group,
                "dob": self._student.dob,
                "address": self._student.address,
            },
            "real_performance": {
                "subjects": self._real_perf.subjects,
                "scores": self._real_perf.scores,
                "average": self._real_perf.average_score(),
            }
        }

        if self._desired_perf:
            data["desired_performance"] = {
                "subjects": self._desired_perf.subjects,
                "desired_scores": self._desired_perf.scores,
                "desired_average": self._desired_perf.average_score()
            }
        else:
            data["desired_performance"] = None

        return data

    def filename_base(self, job_number: str = "PR5") -> str:
        ln = self._student.last_name.replace(" ", "_")
        fn = self._student.first_name.replace(" ", "_")
        pn = self._student.patronymic.replace(" ", "_")
        grp = self._student.group.replace(" ", "_")
        return f"{ln}_{fn}_{pn}_{grp}_{job_number}"







from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Any, Dict
import json
import csv
import os
import xml.etree.ElementTree as ET


class DataSaver(ABC):
    @abstractmethod
    def save(self, data: Dict[str, Any], filename_base: str, out_dir: str = "samples") -> str:
        raise NotImplementedError


class JSONSaver(DataSaver):
    def save(self, data, filename_base: str, out_dir: str = "samples") -> str:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, f"{filename_base}.json")
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        return path


class CSVSaver(DataSaver):
    def save(self, data, filename_base: str, out_dir: str = "samples") -> str:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, f"{filename_base}.csv")
        # Ми збережемо у вигляді плоскої таблиці: student fields + subjects + scores + averages
        student = data.get("student", {})
        real = data.get("real_performance", {})
        desired = data.get("desired_performance", {})

        subjects = real.get("subjects", [])
        scores = real.get("scores", [])
        desired_scores = desired.get("desired_scores") if desired else None

        # Побудова заголовка
        header = ["full_name", "last_name", "first_name", "patronymic", "group", "dob", "address", "real_average", "desired_average"]
        # додаємо колонки для предметів і оцінок
        max_len = max(len(subjects), len(desired_scores) if desired_scores else 0)
        for i in range(max_len):
            header.append(f"subject_{i+1}")
            header.append(f"score_{i+1}")
            header.append(f"desired_score_{i+1}")

        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(header)
            row = [
                student.get("full_name"),
                student.get("last_name"),
                student.get("first_name"),
                student.get("patronymic"),
                student.get("group"),
                student.get("dob"),
                student.get("address"),
                real.get("average"),
                desired.get("desired_average") if desired else None
            ]
            for i in range(max_len):
                row.append(subjects[i] if i < len(subjects) else "")
                row.append(scores[i] if i < len(scores) else "")
                row.append(desired_scores[i] if desired_scores and i < len(desired_scores) else "")
            writer.writerow(row)
        return path


class XMLSaver(DataSaver):
    def save(self, data, filename_base: str, out_dir: str = "samples") -> str:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, f"{filename_base}.xml")

        root = ET.Element("student_record")

        student_el = ET.SubElement(root, "student")
        for k, v in data.get("student", {}).items():
            el = ET.SubElement(student_el, k)
            el.text = "" if v is None else str(v)

        real_el = ET.SubElement(root, "real_performance")
        for k, v in data.get("real_performance", {}).items():
            if isinstance(v, list):
                list_el = ET.SubElement(real_el, k)
                for item in v:
                    it = ET.SubElement(list_el, "item")
                    it.text = str(item)
            else:
                el = ET.SubElement(real_el, k)
                el.text = "" if v is None else str(v)

        desired = data.get("desired_performance")
        desired_el = ET.SubElement(root, "desired_performance")
        if desired is None:
            desired_el.text = ""
        else:
            for k, v in desired.items():
                if isinstance(v, list):
                    list_el = ET.SubElement(desired_el, k)
                    for item in v:
                        it = ET.SubElement(list_el, "item")
                        it.text = str(item)
                else:
                    el = ET.SubElement(desired_el, k)
                    el.text = "" if v is None else str(v)

        tree = ET.ElementTree(root)
        tree.write(path, encoding="utf-8", xml_declaration=True)
        return path





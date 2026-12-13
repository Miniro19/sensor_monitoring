import csv
from datetime import datetime
from typing import List

from .data_source import DataSource
from .measurement import Measurement


class CsvDataSource(DataSource):
    """Источник данных — CSV-файл (sensor_type,value,timestamp)."""

    def __init__(self, name: str, file_path: str, delimiter: str = ",") -> None:
        super().__init__(name)
        self._file_path = file_path
        self._delimiter = delimiter

    @property
    def file_path(self) -> str:
        return self._file_path

    def read_data(self) -> List[Measurement]:
        measurements: List[Measurement] = []
        with open(self._file_path, encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f, delimiter=self._delimiter)
            for row in reader:
                measurements.append(
                    Measurement(
                        sensor_type=row["sensor_type"],
                        value=float(row["value"]),
                        timestamp=datetime.fromisoformat(row["timestamp"]),
                    )
                )
        return measurements
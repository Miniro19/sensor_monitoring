import json
from datetime import datetime
from typing import List

from .data_source import DataSource
from .measurement import Measurement


class JsonDataSource(DataSource):
    """Источник данных — JSON-файл со списком объектов."""

    def __init__(self, name: str, file_path: str) -> None:
        super().__init__(name)
        self._file_path = file_path

    @property
    def file_path(self) -> str:
        return self._file_path

    def read_data(self) -> List[Measurement]:
        with open(self._file_path, encoding="utf-8") as f:
            raw = json.load(f)

        measurements: List[Measurement] = []
        for item in raw:
            measurements.append(
                Measurement(
                    sensor_type=item["sensor_type"],
                    value=float(item["value"]),
                    timestamp=datetime.fromisoformat(item["timestamp"]),
                )
            )
        return measurements
from datetime import datetime


class Measurement:
    """Одно показание датчика: тип, значение, временная метка."""

    __slots__ = ("_sensor_type", "_value", "_timestamp")

    def __init__(self, sensor_type: str, value: float, timestamp: datetime) -> None:
        if not sensor_type:
            raise ValueError("sensor_type не может быть пустым")
        if not isinstance(timestamp, datetime):
            raise TypeError("timestamp должен быть datetime")

        self._sensor_type = sensor_type
        self._value = float(value)
        self._timestamp = timestamp

    # --- Инкапсуляция: доступ только через свойства ---
    @property
    def sensor_type(self) -> str:
        return self._sensor_type

    @property
    def value(self) -> float:
        return self._value

    @property
    def timestamp(self) -> datetime:
        return self._timestamp

    def __str__(self) -> str:
        return (
            f"Measurement({self._sensor_type}: {self._value} "
            f"@ {self._timestamp.isoformat()})"
        )

    def __repr__(self) -> str:
        return (
            f"Measurement(sensor_type={self._sensor_type!r}, "
            f"value={self._value!r}, timestamp={self._timestamp!r})"
        )

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Measurement):
            return NotImplemented
        return (
            self._sensor_type == other._sensor_type
            and self._value == other._value
            and self._timestamp == other._timestamp
        )
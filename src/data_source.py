from abc import ABC, abstractmethod
from typing import List

from .measurement import Measurement


class DataSource(ABC):
    """Абстрактный источник данных о показаниях датчиков."""

    def __init__(self, name: str) -> None:
        if not name:
            raise ValueError("name не может быть пустым")
        self._name = name

    @property
    def name(self) -> str:
        return self._name

    @abstractmethod
    def read_data(self) -> List[Measurement]:
        """Прочитать данные из источника и вернуть список измерений."""
        raise NotImplementedError

    def get_info(self) -> str:
        return f"{self.__class__.__name__}(name={self._name!r})"
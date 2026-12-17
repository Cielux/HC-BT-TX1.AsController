from abc import ABC, abstractmethod


class Mode(ABC):
    @classmethod
    def get_modes(cls):
        return cls.__subclasses__()

    @abstractmethod
    def execute(self, command: str) -> bool:
        pass

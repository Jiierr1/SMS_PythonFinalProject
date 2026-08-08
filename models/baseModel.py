
from abc import ABC, abstractmethod


class baseModel(ABC):
    def __init__(self, id, name):
        self.id = id
        self.name = name
#getter
    @property
    def id(self):
        return self._id
    @property
    def name(self):
        return self._name
#setter
    @id.setter
    def id(self, value):
        self._id = value
    @name.setter
    def name(self, value):
        self._name = value
    @abstractmethod
    def display(self):
        pass
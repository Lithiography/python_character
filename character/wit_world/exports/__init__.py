from typing import TypeVar, Generic, Union, Optional, Protocol, Tuple, List, Any, Self
from types import TracebackType
from enum import Flag, Enum, auto
from dataclasses import dataclass
from abc import abstractmethod
import weakref

from ..types import Result, Ok, Err, Some
from ..exports import battle

class Battle(Protocol):

    @abstractmethod
    def new_character(self) -> battle.Character:
        raise NotImplementedError



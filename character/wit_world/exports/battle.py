from typing import TypeVar, Generic, Union, Optional, Protocol, Tuple, List, Any, Self
from types import TracebackType
from enum import Flag, Enum, auto
from dataclasses import dataclass
from abc import abstractmethod
import weakref

from ..types import Result, Ok, Err, Some


class DamageResult(Enum):
    DEFAULT = 0
    HIT = 1
    DEFEND = 2
    MISS = 3

class CharacterMove(Protocol):
    
    @abstractmethod
    def get_name(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def set_name(self, value: str) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_mana_cost(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def use_move(self, user: Any, target: Any) -> DamageResult:
        raise NotImplementedError


class Character(Protocol):
    """
    First-class handle types
    """
    
    @abstractmethod
    def get_hp(self) -> int:
        """
        example methods you might want:
        """
        raise NotImplementedError

    @abstractmethod
    def set_hp(self, amount: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_mp(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def set_mp(self, amount: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_atk(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def set_atk(self, amount: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_def(self) -> int:
        raise NotImplementedError

    @abstractmethod
    def set_def(self, amount: int) -> None:
        raise NotImplementedError

    @abstractmethod
    def get_moves(self) -> List[CharacterMove]:
        raise NotImplementedError

    @abstractmethod
    def get_name(self) -> str:
        raise NotImplementedError

    @abstractmethod
    def set_name(self, value: str) -> None:
        raise NotImplementedError



import uuid
from typing import Generic, TypeVar
from dataclasses import dataclass, field


T = TypeVar("T")

@dataclass
class MutationResult(Generic[T]):
    response: T | None = None
    affected_deps: list[uuid.UUID] = field(default_factory=list)

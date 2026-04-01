from typing import Any, Dict, Type, TypeVar

T = TypeVar("T")


class SingletonMeta(type):
    _instances: Dict[Type[Any], Any] = {}

    def __call__(cls: Type[T], *args: Any, **kwargs: Any) -> T:
        """a calling function"""
        if cls not in cls._instances:
            instance: T = super().__call__(*args, **kwargs)
            cls._instances[cls] = instance

        return cls._instances[cls]


class Singleton(metaclass=SingletonMeta):
    def __init__(self) -> None:
        """an initialising func"""
        print("Creating instance")


obj1: Singleton = Singleton()
obj2: Singleton = Singleton()
print(obj1 is obj2)

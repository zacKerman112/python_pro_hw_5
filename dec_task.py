import functools
from typing import Any, Callable, Type, TypeVar, Tuple

T = TypeVar("T", bound=Type[Any])


def log_methods(cls: T) -> T:
    """a logging methods function"""
    for attr_name, attr_value in vars(cls).items():
        if callable(attr_value) and not attr_name.startswith("__"):
            def make_wrapper(func: Callable[..., Any]) -> Callable[..., Any]:
                """a making wrapper function"""

                @functools.wraps(func)
                def wrapper(*args: Any, **kwargs: Any) -> Any:
                    """wrapper itself"""
                    clean_args: Tuple[Any, ...] = args[1:]
                    print(f"Logging: {func.__name__} called with {clean_args}")
                    return func(*args, **kwargs)

                return wrapper

            setattr(cls, attr_name, make_wrapper(attr_value))

    return cls


@log_methods
class MyClass:
    def add(self, a: int, b: int) -> int:
        """an adding function"""
        return a + b

    def subtract(self, a: int, b: int) -> int:
        """substraction func"""
        return a - b


obj: MyClass = MyClass()
obj.add(5, 3)
obj.subtract(5, 3)

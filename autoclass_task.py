from typing import Any, Callable, Dict, Type


def create_class(class_name: str, methods: Dict[str, Callable[..., Any]]) -> Type[Any]:
    """a class creating function"""
    new_class: Type[Any] = type(class_name, (object,), methods)
    return new_class


def say_hello(self: Any) -> str:
    """a function that says hello"""
    return f"I`m an instance of a class {self.__class__.__name__}"


def add(self: Any, a: int, b: int) -> int:
    """an adding func"""
    return a + b


my_methods: Dict[str, Callable[..., Any]] = {
    "greeting": say_hello,
    "adding": add,
}

New_class: Type[Any] = create_class("New Class", my_methods)

cls: Any = New_class()
print(cls.greeting())
print(cls.adding(10, 5))

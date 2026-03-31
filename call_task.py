from typing import Any, Callable

def call_function(obj: Any, method_name: str, *args: Any) -> Any:

    method: Callable[..., Any] = getattr(obj, method_name)

    return method(*args)


class Calculator:
    def add(self, a: int, b: int) -> int:
        return a + b

    def subtract(self, a: int, b: int) -> int:
        return a - b


calc: Calculator = Calculator()

print(call_function(calc, "add", 10, 5))       # 15
print(call_function(calc, "subtract", 10, 5))  # 5
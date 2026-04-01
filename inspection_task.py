import inspect
import importlib
from typing import Any, List, Tuple, Callable
from types import ModuleType


def analyse_module(module_name: str) -> None:
    """an analysing module function"""
    try:
        module: ModuleType = importlib.import_module(module_name)
    except ImportError:
        print(f"Module: {module_name} was not found")
        return

    print(f"Module analysis: {module_name}")
    print("=" * 30)

    functions: List[Tuple[str, Callable[..., Any]]] = inspect.getmembers(module, inspect.isroutine)

    print("Functions:")

    if not functions:
        print("- <no functions in the module>")
    else:
        for name, func in functions:
            try:
                sig: inspect.Signature = inspect.signature(func)
                print(f"- {name}{sig}")
            except ValueError:
                print(f"- {name}(...)")

    print("\nClasses: ")

    classes: List[Tuple[str, type]] = inspect.getmembers(module, inspect.isclass)

    if not classes:
        print("- <no classes in the modules>")
    else:
        for name, cls in classes:
            print(f"- {name}")


analyse_module("math")

from typing import Any, List, Dict


def analyze_object(obj: Any) -> None:
    """an analysing function"""
    print("======== Object analysis ========")
    print()

    obj_type: type = type(obj)
    print(f"Type of object: {obj_type}")
    print()

    obj_elements: List[str] = dir(obj)
    print(f"The list of elements: {obj_elements}")
    print()

    print("======== Object analysis ========")

    if hasattr(obj, '__dict__'):

        obj_dict: Dict[str, Any] = obj.__dict__
        for attr_name, attr_value in obj_dict.items():
            # .__name__ всегда возвращает строку
            attr_type: str = type(attr_value).__name__
            print(f"Attribute '{attr_name}: type {attr_type}'")
            print()
    else:
        print("This object has no list of objects")


class MyClass:
    def __init__(self, value: Any) -> None:
        """an initialising func"""
        self.value: Any = value

    def say_hello(self) -> str:
        """a hello-saying function"""
        return f"Hello, {self.value}"


obj: MyClass = MyClass("World")
analyze_object(obj)

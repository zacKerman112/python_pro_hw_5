from typing import Any, Dict, List, Tuple, Type


class LimitedAttributesMeta(type):
    def __new__(
            mcs: Type["LimitedAttributesMeta"],
            name: str,
            bases: Tuple[type, ...],
            namespace: Dict[str, Any]
    ) -> "LimitedAttributesMeta":
        """a creating new class function"""
        user_attributes: List[str] = [
            attr for attr in namespace
            if not attr.startswith("__")
        ]
        max_limit: int = 3
        if len(user_attributes) > max_limit:
            raise TypeError(
                f"Class '{name}' can`t contain more than {max_limit} attributes. "
                f"Found: {len(user_attributes)} ({', '.join(user_attributes)})"
            )

        return super().__new__(mcs, name, bases, namespace)


class LimitedClass(metaclass=LimitedAttributesMeta):
    attr1: int = 1
    attr2: int = 2
    attr3: int = 3


print("Class created successfully!")

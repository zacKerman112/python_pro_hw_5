from typing import Any

class MutableClass:
    def add_attr(self, name: str, value: Any) -> None:
        setattr(self, name, value)
        print(f"An attribute '{name}' has been set successfully")

    def del_attr(self, name: str) -> None:
        if hasattr(self, name):
            delattr(self, name)
            print(f"An attribute '{name}' has been deleted successfully")
        else:
            print(f"Could not find an attribute '{name}'")

obj: MutableClass = MutableClass()

obj.add_attr("nickname", "Zack")
print(getattr(obj, "nickname", "Not found"))

obj.del_attr("nickname")
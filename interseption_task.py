from typing import Any, Callable, Dict, Tuple


class Proxy:
    def __init__(self, target_obj: Any) -> None:
        """an initialising function"""
        self.target_obj: Any = target_obj

    def __getattribute__(self, name: str) -> Any:
        """a function for getting an attribute"""
        target: Any = super().__getattribute__('target_obj')
        attr: Any = getattr(target, name)

        if callable(attr):
            def wrapper(*args: Any, **kwargs: Any) -> Any:
                """a wrapper function"""
                print(f"[LOG] calling method {name}")
                print(f"[LOG] arguments: positional={args}, keyword={kwargs}")

                result: Any = attr(*args, **kwargs)

                print(f"[LOG] Method '{name}' finished work\n")
                return result

            return wrapper

        return attr


class SmartHomeScanner:
    def scan_network(self, timeout: int = 5) -> str:
        """scanning function"""
        return f"The net was scanned in {timeout} sec. Devices found: 12"

    def connect_device(self, device_id: str) -> str:
        """a connection func"""
        return f"Device {device_id} connected!"


scanner: SmartHomeScanner = SmartHomeScanner()
proxy_scanner: Proxy = Proxy(scanner)

print(proxy_scanner.scan_network(timeout=10))
print(proxy_scanner.connect_device("Smart-Bulb-01"))

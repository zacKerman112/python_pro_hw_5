from typing import Any, Callable


class Robot:
    def walk(self) -> None:
        """a function defined for walking"""
        print("Robot is walking")


def fly(self: Any) -> None:
    """a function defined for flying"""
    print("Robot is flying")


Robot.fly: Callable[[Any], None] = fly

my_robot: Robot = Robot()
my_robot.walk()
my_robot.fly()

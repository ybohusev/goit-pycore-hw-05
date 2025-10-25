from typing import Callable, Generator
import re

def generator_numbers(text: str) -> Generator[float, None, None]:
    for match in re.finditer(r"\d+.?\d*", text):
        yield float(match.group())

def sum_profit(text: str, func: Callable[[str], Generator[float, None, None]]) -> float:
    return sum(func(text))
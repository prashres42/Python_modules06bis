from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):

    def __init__(self) -> None:
        self.cont: int = 0
        self.lst: list[tuple[int, str]] = []

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def store(self, items: list[str]) -> None:
        for item in items:
            self.lst.append((self.cont, item))
            self.cont += 1

    def output(self) -> tuple[int, str]:
        return self.lst.pop(0)


class NumericProcessor(DataProcessor):
    @staticmethod
    def is_number(value: Any) -> bool:
        return isinstance(value, (int, float)) and not isinstance(value, bool)

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return all(self.is_number(item) for item in data)
        return self.is_number(data)

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Invalid numeric data")
        items = data if isinstance(data, list) else [data]
        self.store([str(item) for item in items])


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return all(isinstance(item, str) for item in data)
        return isinstance(data, str)

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Invalid text data")
        items = data if isinstance(data, list) else [data]
        self.store(items)


class LogProcessor(DataProcessor):
    @staticmethod
    def is_log(value: Any) -> bool:
        return isinstance(value, dict) and all(
            isinstance(key, str) and isinstance(val, str)
            for key, val in value.items()
        )

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return all(self.is_log(item) for item in data)
        return self.is_log(data)

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Invalid log data")
        items = data if isinstance(data, list) else [data]
        self.store([": ".join(entry.values())for entry in items])


def extract(processor: DataProcessor, count: int, label: str) -> None:
    word = "value" if count == 1 else "values"
    print(f"Extracting {count} {word}...")
    for _ in range(count):
        rank, value = processor.output()
        print(f" {label} {rank}: {value}")


def main() -> None:
    print("=== Code Nexus - Data processor ===")
    print()
    print("Testing Numeric Processor...")
    numeric = NumericProcessor()
    print(f"Trying to validate input '42': {numeric.validate(42)}")
    print(f"Trying to validate input 'hello': {numeric.validate('hello')}")
    print("Test invalid ingestion of string 'foo' without prior "
          "validation")
    try:
        numeric.ingest("foo")
    except ValueError as error:
        print(f"Got exception : {error}")
    numbers: list[int | float] = [1, 2, 3, 4, 5]
    print(f"Processing data:{numbers}")
    numeric.ingest(numbers)
    extract(numeric, 3, "Numeric values")

    print("\nTesting Text Processor...")
    Text = TextProcessor()
    print(f"Trying to validate input '42': {Text.validate(42)}")
    texts: list[str] = ["Hello", "Nexus", "World"]
    print(f"Processing data:{texts}")
    Text.ingest(texts)
    extract(Text, 1, "Text values")

    print("\nTesting Log Processor...")
    Log = LogProcessor()
    print(f"Trying to validate input 'Hello': {Log.validate(42)}")
    Logs: list[dict[str, str]] = [
                {"log_level": "NOTICE", "log_message": "Connection to server"},
                {"log_level": "ERROR", "log_message": "Unathorized access!!"},
            ]
    print(f"Processing data:{Logs}")
    Log.ingest(Logs)
    extract(Log, 2, "Log entry")


if __name__ == "__main__":
    main()

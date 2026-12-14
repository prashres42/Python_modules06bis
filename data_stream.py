from typing import Any
from abc import ABC, abstractmethod


class DataProcessor(ABC):

    def __init__(self, name: str) -> None:
        self.cont: int = 0
        self.lst: list[tuple[int, str]] = []
        self.name = name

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

    def remaining(self) -> int:
        return len(self.lst)


class NumericProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__("Numeric Processor")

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

    def __init__(self) -> None:
        super().__init__("Text Processor")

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

    def __init__(self) -> None:
        super().__init__("Log Processor")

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
        self.store([": ".join(entry.values()) for entry in items])


def extract(processor: DataProcessor, count: int, label: str) -> None:
    word = "value" if count == 1 else "values"
    print(f"Extracting {count} {word}...")
    for _ in range(count):
        rank, value = processor.output()
        print(f" {label} {rank}: {value}")


class DataStream:

    def __init__(self) -> None:
        self.processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self.processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for elements in stream:
            for proc in self.processors:
                if proc.validate(elements):
                    proc.ingest(elements)
                    break
            else:
                print("Data stream error - Cant process element in stream: "
                      f"{elements}")

    def print_processors_stats(self) -> None:
        print("=== DataStream Statistics ===")
        if len(self.processors) == 0:
            print("No processor found, no data\n")
            return
        for proc in self.processors:
            print(f"{proc.name}: total {proc.cont} items processed, "
                  f"remaining {proc.remaining()} on processor")


def consume(proc: DataProcessor, count: int) -> None:
    for _ in range(count):
        proc.output()


def main() -> None:
    print("=== Code Nexus - Data Stream ===\n")
    print("Initialize Data stream")
    stream = DataStream()
    stream.print_processors_stats()

    print("Registering Numeric Processor\n")
    numeric = NumericProcessor()
    stream.register_processor(numeric)
    batch: list[Any] = [
        "Hello World",
        [3.14, -2, 2.44],
        [
            {"log_level": "Warning", "log_message": "error"},
            {"log_level": "INFO", "log_message": "User is connected"},
        ],
        42,
        ["Hi", "five"]
    ]
    print(f"Send first batch of data on stream: {batch}")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print("\nRegistering other data processors")
    text = TextProcessor()
    log = LogProcessor()
    stream.register_processor(text)
    stream.register_processor(log)
    print("Send the same batch again")
    stream.process_stream(batch)
    stream.print_processors_stats()

    print("\nConsume some elements from the data processors: "
          "Numeric 3, Text 2, Log 1")
    consume(numeric, 3)
    consume(text, 2)
    consume(log, 1)
    stream.print_processors_stats()


if __name__ == "__main__":
    main()

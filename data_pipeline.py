from typing import Any, Protocol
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


class ExportPlugin(Protocol):

    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...


class CSVPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")
        print(",".join([value for _, value in data]))


class JSONPlugin:
    @staticmethod
    def quote(text: str) -> str:
        escaped = text.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'

    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("JSON Output:")
        pairs = [f"{self.quote(f'item_{rank}')}: {self.quote(value)}"
                 for rank, value in data]
        print("{" + ", ".join(pairs) + "}")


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

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        for proc in self.processors:
            data = [proc.output() for _ in range(min(nb, proc.remaining()))]
            plugin.process_output(data)


def consume(proc: DataProcessor, count: int) -> None:
    for _ in range(count):
        proc.output()


def main() -> None:
    print("=== Code Nexus - Data Pipeline ===\n")
    print("Initialize Data stream")
    stream = DataStream()
    stream.print_processors_stats()

    print("Registering Processor\n")
    stream.register_processor(NumericProcessor())
    stream.register_processor(TextProcessor())
    stream.register_processor(LogProcessor())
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
    print(f"Send first batch of data on stream: {batch}\n")
    stream.process_stream(batch)
    stream.print_processors_stats()
    print()
    print("Send 3 processed data from each processor to CSV plugin:")
    stream.output_pipeline(3, CSVPlugin())
    print()
    stream.print_processors_stats()
    print()
    batch2: list[Any] = [
            21,
            ["I love AI", "LLMs are wonderful", "Stay healthy"],
            [
                {"log_level": "Warning", "log_message": "error"},
                {"log_level": "INFO", "log_message": "User is connected"},
            ],
            [42, 69, 67],
            "Hi World",
        ]
    print(f"Send second batch of data on stream: {batch2}")
    stream.process_stream(batch2)
    print()
    stream.print_processors_stats()
    print()
    print("Send 5 processed data from each processor to JSON plugin:")
    stream.output_pipeline(5, JSONPlugin())
    print()
    stream.print_processors_stats()


if __name__ == "__main__":
    main()

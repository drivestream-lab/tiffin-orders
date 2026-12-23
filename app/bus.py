class Bus:
    """In-process stand-in for the message broker."""

    def __init__(self) -> None:
        self.sent: list[tuple[str, dict]] = []

    def send(self, topic: str, message: dict) -> None:
        self.sent.append((topic, message))


bus = Bus()

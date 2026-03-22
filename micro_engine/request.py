from __future__ import annotations


class Request:
    def __init__(self, raw_text: str) -> None:
        self.raw_text = raw_text
        self.method = ""
        self.path = ""
        self.headers: dict[str, str] = {}
        self._parse()

    def _parse(self) -> None:
        lines = self.raw_text.split("\r\n")
        if not lines or not lines[0]:
            return

        first_line = lines[0].split()
        if len(first_line) >= 2:
            self.method = first_line[0]
            self.path = first_line[1]

        for line in lines[1:]:
            if not line:
                break
            if ":" not in line:
                continue
            key, value = line.split(":", 1)
            self.headers[key.strip()] = value.strip()

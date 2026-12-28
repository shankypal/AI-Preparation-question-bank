class Lines:
    def __init__(self, text: str):
        self.text = text

    def __iter__(self):
        for line in self.text.splitlines():
            if value := line.strip():
                yield value

source = Lines(" red\n\nblue ")
print(list(source), list(source))

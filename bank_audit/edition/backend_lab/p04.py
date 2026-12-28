from typing import Protocol

class Provider(Protocol):
    def generate(self, prompt: str) -> str: ...

class Offline:
    def generate(self, prompt: str) -> str:
        raise ConnectionError("offline")

class Echo:
    def generate(self, prompt: str) -> str:
        return prompt

def ask(providers: list[Provider], prompt: str) -> str:
    for provider in providers:
        try:
            return provider.generate(prompt)
        except ConnectionError:
            continue
    raise RuntimeError("no provider available")

print(ask([Offline(), Echo()], "hello"))

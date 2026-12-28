from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class Price:
    incoming: int
    outgoing: int

    def bill(self, inputs: int, outputs: int) -> int:
        if min(inputs, outputs, self.incoming, self.outgoing) < 0:
            raise ValueError("negative usage or rate")
        return inputs*self.incoming + outputs*self.outgoing

print(Price(2, 5).bill(10, 4))

from dataclasses import dataclass, replace


@dataclass(frozen=True, kw_only=True)  # ← change 1
class Gig:
    title: str
    location: str
    rate: float
    tags: tuple[str, ...] = ()
    remote: bool = False

    @property
    def is_well_paid(self) -> bool:
        return self.rate >= 50


g = Gig(title="Logo design", location="Kuala Lumpur", rate=40.0)
print(g)  # Gig(title='Logo design', location='Kuala Lumpur', rate=40.0, ...)
print(
    g == Gig(title="Logo design", location="Kuala Lumpur", rate=40.0)
)  # True, compares by value like Equatable
g2 = replace(g, rate=60.0)  # a new copy with one field changed
print(g2.is_well_paid)  # True
# g.rate = 99  # FrozenInstanceError (pyright flags it before you even run it)

from typing import Any


def find_rate(
    rates: dict[str, int], title: str
) -> int | None:  # Swift: [String: Int], Int?
    return rates.get(
        title
    )  # .get returns None if the key is missing (like a dictionary lookup in Swift)


rates: dict[str, int] = {"iOS Dev": 60, "Backend": 70}

rate = find_rate(rates, "iOS Dev")
# print(rate + 10)                   # Pyright error: rate might be None (like forgetting to unwrap)

if rate is not None:  # Swift: if let rate
    print(rate + 10)  # Pyright now knows rate is int

tags: list[str] = ["swift", "python"]
raw: dict[str, Any] = {
    "title": "iOS Dev",
    "rate": 60,
}  # Any = like Swift's [String: Any] from JSON

title = raw["title"]  # type is Any: Pyright can't help you here
if isinstance(title, str):  # Swift: if let title = raw["title"] as? String
    print(title.upper())


def get_location(gig: dict[str, Any]) -> str | None:
    location = gig["location"]
    if isinstance(location, str):
        return location
    return None


print(get_location({"location": "kl"}))
print(get_location({"location": 123}))
# print(get_location({}))

def format_rate(rate: int, *, currency: str = "$", per: str = "hr") -> str:
    return f"{currency}{rate}/{per}"


print(format_rate(300, currency="RM"))
print(format_rate(300, currency="$", per="day"))

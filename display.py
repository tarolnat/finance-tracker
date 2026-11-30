def print_banner(title: str) -> None:
    width = 60
    print("\n" + "=" * width)
    print(title.center(width))
    print("=" * width)

def print_table(headers, rows) -> None:
    if not rows:
        print("(no data)")
        return
    col_widths = [len(str(h)) for h in headers]
    for row in rows:
        for i, cell in enumerate(row):
            col_widths[i] = max(col_widths[i], len(str(cell)))
    fmt = " | ".join(f"{{:<{w}}}" for w in col_widths)
    print(fmt.format(*headers))
    print("-+-".join("-" * w for w in col_widths))
    for row in rows:
        print(fmt.format(*[str(c) for c in row]))
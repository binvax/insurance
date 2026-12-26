def calc_retention_rate(renewed: int, total: int) -> float:
    return (renewed / total) * 100 if total else 0.0

if __name__ == "__main__":
    rate = calc_retention_rate(84, 100)
    print(f"Renewal rate: {rate:.1f}%")

def ft_harvest_total() -> None:
    d1 = int(input("Enter harvest for Day 1 (kg): "))
    d2 = int(input("Enter harvest for day 2 (kg): "))
    d3 = int(input("Enter harvest for day 3 (kg): "))
    total = d1+d2+d3
    print(f"Total harvest: {total} kg")

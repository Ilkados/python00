def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    nice_name = seed_type.capitalize()

    if unit == "packets":
        print(f"{nice_name} seeds: {quantity} packets available")
    elif unit == "grams":
        print(f"{nice_name} seeds: {quantity} grams total")
    elif unit == "area":
        print(f"{nice_name} seeds: covers {quantity} square meters")
    else:
        print("unkown unit type")

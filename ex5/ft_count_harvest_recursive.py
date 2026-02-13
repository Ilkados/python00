def ft_count_harvest_recursive() -> None:
    n = int(input("Days until harvest: "))

    def count(day: int) -> None:
        if day > n:
            print("Harvest time!")
            return
        print("Day {day}")
        count(day + 1)
    count(1)

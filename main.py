from park import Park
from ui import UI


def main() -> None:

    my_park = Park()

    #запуск інтерфейсу
    UI.run(park = my_park)


if __name__ == "__main__":
    main()

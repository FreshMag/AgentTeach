from weather_service import get_weekly_weather


def main():
    print(get_weekly_weather("Milan"))
    print("\n" + "="*50 + "\n")

    print(get_weekly_weather("Rome"))


if __name__ == "__main__":
    main()


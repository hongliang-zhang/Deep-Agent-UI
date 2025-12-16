from datetime import datetime, timezone


def main() -> None:
    now = datetime.now(timezone.utc).astimezone()
    print(now.isoformat())


if __name__ == "__main__":
    main()

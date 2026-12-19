
import logging
import os

from config import Config
from sync import sync
from timetree import TimeTree

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def main():
    Config.validate()

    # カレンダー一覧の確認モード
    if os.getenv("LIST_TIMETREE_CALENDARS"):
        client = TimeTree()
        client.login(
            Config.TIMETREE_EMAIL,
            Config.TIMETREE_PASSWORD,
        )

        calendars = client.get_calendars()

        print("Available TimeTree calendars:")

        for calendar in calendars:
            print(
                f"name={calendar.get('name', '(名前なし)')}, "
                f"code={calendar.get('alias_code', '(コードなし)')}"
            )

        return

    # チームカレンダーを同期
    sync(
        Config.TIMETREE_CALENDAR_CODE,
        Config.GOOGLE_CALENDAR_ID,
        "Team",
    )

    # プライベートカレンダーを同期
    sync(
        Config.TIMETREE_PRIVATE_CALENDAR_CODE,
        Config.GOOGLE_PRIVATE_CALENDAR_ID,
        "Private",
    )

    logger.info("All calendar syncs completed.")


if __name__ == "__main__":
    main()

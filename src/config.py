    @classmethod
    def validate(cls):
        required = {
            "TIMETREE_EMAIL": cls.TIMETREE_EMAIL,
            "TIMETREE_PASSWORD": cls.TIMETREE_PASSWORD,
            "GOOGLE_SERVICE_ACCOUNT_JSON": cls.GOOGLE_SERVICE_ACCOUNT_JSON,
            "GOOGLE_CALENDAR_ID": cls.GOOGLE_CALENDAR_ID,
        }

        if not os.getenv("LIST_TIMETREE_CALENDARS"):
            required["TIMETREE_CALENDAR_CODE"] = cls.TIMETREE_CALENDAR_CODE

        missing = [key for key, value in required.items() if not value]
        if missing:
            raise RuntimeError("Missing environment variables: " + ", ".join(missing))

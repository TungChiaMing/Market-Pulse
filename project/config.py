import os

from dotenv import load_dotenv

from project.util import db

load_dotenv()


LINE_CHANNEL_SECRET = os.getenv("LINE_CHANNEL_SECRET")
LINE_CHANNEL_ACCESS_TOKEN = os.getenv("LINE_CHANNEL_ACCESS_TOKEN")

admin_ids = [
    os.getenv("ADMIN1_LINE_USER_ID"),
    os.getenv("ADMIN2_LINE_USER_ID"),
    os.getenv("ADMIN3_LINE_USER_ID"),
]
for admin_id in admin_ids:
    db.add_subscriber(admin_id) if admin_id else None
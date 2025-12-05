import os


port = int(os.getenv("PORT", 8001))
bind = f"0.0.0.0:{port}"

workers = 4
threads = 4

profile = os.getenv("PROFILE", "production").lower()
if profile == "production":
    loglevel = "info"
elif profile in ("development", "dev", "local"):
    loglevel = "debug"
elif profile in ("staging", "test", "qa"):
    loglevel = "debug"
else:
    loglevel = "info"

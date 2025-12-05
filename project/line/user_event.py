from project.util import db

def handle_follow(event) -> None:
    user_id = event.source.user_id
    db.add_subscriber(user_id)
    print(f"User follow! user_id: {user_id}")


def handle_unfollow(event) -> None:
    user_id = event.source.user_id
    db.remove_subscriber(user_id)
    print(f"User leave! user_id: {user_id}")
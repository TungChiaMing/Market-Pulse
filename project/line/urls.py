from fastapi import APIRouter, HTTPException, Request
from linebot import LineBotApi, WebhookHandler
from linebot.exceptions import InvalidSignatureError, LineBotApiError
from linebot.models import *

from project.line import message_event, user_event
from project.util import db
from project import config

line_bot_api = LineBotApi(config.LINE_CHANNEL_ACCESS_TOKEN)
handler = WebhookHandler(config.LINE_CHANNEL_SECRET)

line_app = APIRouter()


@line_app.post("/callback")
async def callback(request: Request) -> str:
    """LINE Bot webhook callback

    Args:
        request (Request): Request Object.

    Raises:
        HTTPException: Invalid Signature Error

    Returns:
        str: OK
    """
    signature = request.headers["X-Line-Signature"]
    body = await request.body()
    
    # handle webhook body
    try:
        handler.handle(body.decode(), signature)
    except InvalidSignatureError:
        raise HTTPException(status_code=400, detail="Missing Parameter")
    return "OK"


@line_app.post("/tradingview/alert")
async def tradingview_alert(request: Request) -> str:
    """TradingView webhook

    Args:
        request (Request): Request Object.

    Returns:
        str: OK
    """
    raw_body = await request.body()
    raw_text = raw_body.decode("utf-8").strip()

    user_ids = db.get_all_subscribers()

    for user in user_ids: 
        try:
            message = TextSendMessage(text=str(raw_text))
            line_bot_api.push_message(to=user, messages=message)
            print(f"Push message to user_id: {user}")
        except LineBotApiError as e:
            print(f"Failed to push {user}, error={e.status_code}, detail={e.error}")
            continue
    return "OK"


@handler.add(FollowEvent)
def handle_follow(event) -> None:
    """Event - User add LINE Bot as friend"""
    user_event.handle_follow(event=event)


@handler.add(UnfollowEvent)
def handle_unfollow(event) -> None:
    """Event - User blocked LINE Bot"""
    user_event.handle_unfollow(event=event)


@handler.add(MessageEvent, message=(TextMessage))
def handle_message(event) -> None:
    """Event - User sent message"""
    message_event.handle_message(event=event)

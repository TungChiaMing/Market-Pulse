from linebot import LineBotApi
from linebot.models import TextMessage, TextSendMessage


from project import config

line_bot_api = LineBotApi(config.LINE_CHANNEL_ACCESS_TOKEN)


def handle_message(event) -> None:
    reply_token = event.reply_token

    if isinstance(event.message, TextMessage):
        reply_message = """目前我只會固定發送台指全日盤均振幅、最大振幅給您喔！請稍後，感謝您！"""
        messages = TextSendMessage(text=reply_message)
        line_bot_api.reply_message(reply_token=reply_token, messages=messages)
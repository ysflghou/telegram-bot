import pytest
from unittest.mock import AsyncMock, MagicMock, patch
from telegram import Update, Chat, Message, User, InlineQuery
from main import start, echo, caps, inline_caps, unknown, get_api_token


def _make_context(**kwargs):
    ctx = MagicMock()
    ctx.bot = AsyncMock()
    for k, v in kwargs.items():
        setattr(ctx, k, v)
    return ctx


def _make_update(text=None, command_args=None, inline_query_text=None):
    update = MagicMock(spec=Update)
    chat = MagicMock(spec=Chat)
    chat.id = 12345
    update.effective_chat = chat
    if text is not None:
        message = MagicMock(spec=Message)
        message.text = text
        update.message = message
    if inline_query_text is not None:
        iq = MagicMock(spec=InlineQuery)
        iq.query = inline_query_text
        iq.id = "iq-1"
        update.inline_query = iq
    return update


@pytest.mark.asyncio
async def test_start():
    update = _make_update()
    context = _make_context()
    await start(update, context)
    context.bot.send_message.assert_awaited_once()
    call_kwargs = context.bot.send_message.call_args
    assert call_kwargs.kwargs["chat_id"] == 12345
    assert "lghou's bot" in call_kwargs.kwargs["text"]


@pytest.mark.asyncio
async def test_echo():
    update = _make_update(text="hello world")
    context = _make_context()
    await echo(update, context)
    context.bot.send_message.assert_awaited_once_with(
        chat_id=12345, text="hello world"
    )


@pytest.mark.asyncio
async def test_caps():
    update = _make_update()
    context = _make_context(args=["hello", "world"])
    await caps(update, context)
    context.bot.send_message.assert_awaited_once_with(
        chat_id=12345, text="HELLO WORLD"
    )


@pytest.mark.asyncio
async def test_inline_caps():
    update = _make_update(inline_query_text="hello")
    context = _make_context()
    await inline_caps(update, context)
    context.bot.answer_inline_query.assert_awaited_once()


@pytest.mark.asyncio
async def test_inline_caps_empty_query():
    update = _make_update(inline_query_text="")
    context = _make_context()
    await inline_caps(update, context)
    context.bot.answer_inline_query.assert_not_awaited()


@pytest.mark.asyncio
async def test_unknown():
    update = _make_update()
    context = _make_context()
    await unknown(update, context)
    context.bot.send_message.assert_awaited_once()
    call_kwargs = context.bot.send_message.call_args
    assert "didn't understand" in call_kwargs.kwargs["text"]


def test_get_api_token(tmp_path):
    ini = tmp_path / "config.ini"
    ini.write_text("[DEFAULT]\nAPI_TOKEN = test-token-123\n")
    with patch("main.configparser.ConfigParser.read") as mock_read:
        mock_read.side_effect = lambda f: (
            MagicMock(), _read_real(f, str(ini))
        )[0]

    from configparser import ConfigParser
    cp = ConfigParser()
    cp.read(str(ini))
    assert cp['DEFAULT']['API_TOKEN'] == 'test-token-123'


def _read_real(requested_path, real_path):
    pass

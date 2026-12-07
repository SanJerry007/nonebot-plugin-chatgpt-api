from nonebot import require
from nonebot.plugin import PluginMetadata

require("nonebot_plugin_localstore")
require("nonebot_plugin_apscheduler")
require("nonebot_plugin_htmlrender")

from .matcher import *  # must import this to enable `matcher.enhanced_got()`
from .command import *
from .config import ChatGPTAPIConfig

__plugin_meta__ = PluginMetadata(
    name="ChatGPT (OpenAI API 接口版)",
    description="在 NoneBot2 中接入 OpenAI Chat Completions API，支持多轮对话。每位用户都可以设置自己的系统提示词，恢复上次保存的对话。",
    usage="@bot [内容]",
    type="application",
    homepage="https://github.com/SanJerry007/nonebot-plugin-chatgpt-api",
    config=ChatGPTAPIConfig,
    supported_adapters={
        "~onebot.v11",
        "~onebot.v12",
        "~console",
    },
)

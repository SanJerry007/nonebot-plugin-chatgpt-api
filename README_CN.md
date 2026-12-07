# NoneBot ChatGPT API 插件

[English](https://github.com/SanJerry007/nonebot-plugin-chatgpt-api/blob/master/README.md) | [简体中文](https://github.com/SanJerry007/nonebot-plugin-chatgpt-api/blob/master/README_CN.md)

在 NoneBot2 中接入 OpenAI Chat Completions API，支持多轮对话。每位用户都可以设置自己的系统提示词，恢复上次保存的对话。

在群里 @机器人 提问，再次 @机器人 即可追问。回复默认是文本，也可以把 Markdown 回复渲染成图片。

## 从源码安装

PyPI 上的 1.1.5 版启动时会把插件配置写入日志，其中可能包含 API 密钥。在机器人的 Python 环境里，从这份修正后的源码目录运行：

```shell
python -m pip install .
```

在 `bot.py` 中调用 `nonebot.load_plugin("nonebot_plugin_chatgpt_api")`。如果旧日志已对外共享，请轮换其中的密钥。

## 配置

在 NoneBot2 项目的 `.env` 中设置 `chatgpt_api_key`。如需更换服务商，请填写兼容接口的 `chatgpt_base_url` 和对应的 `chatgpt_model`。

| 设置 | 默认值 | 用途 |
| --- | --- | --- |
| `chatgpt_model` | `gpt-4o` | 请求使用的模型 |
| `chatgpt_return_image` | `False` | 把回复渲染为图片 |
| `chatgpt_cd_time` | `5` | 同一用户两次发送消息之间的秒数 |
| `chatgpt_timeout_time_chat` | `10` | 对话因闲置而重置前的分钟数 |
| `chatgpt_log_chat_history` | `True` | 保存对话以供恢复 |

插件默认还会保存 API 调用统计和系统提示词。全部选项见[配置模型](https://github.com/SanJerry007/nonebot-plugin-chatgpt-api/blob/master/nonebot_plugin_chatgpt_api/config.py)，缓存位置见 [localstore 文档](https://github.com/nonebot/plugin-localstore#cache-path)。

## 聊天命令

默认配置下，`@机器人`加任意文本即可开始聊天。

|    指令    |  范围   |    说明     |
|:--------:|:-----:|:---------:|
| `/help` 或 `/帮助` | 群聊/私聊 | 查看插件的使用帮助 |
| @机器人 提示词 | 群聊/私聊 |  修改系统提示词  |
| @机器人 刷新  | 群聊/私聊 |  开启新的对话   |
| @机器人 恢复  | 群聊/私聊 |  恢复上次的对话  |

## 插件对比

| 插件 | 接入方式 |
| --- | --- |
| [本插件](https://github.com/SanJerry007/nonebot-plugin-chatgpt-api/blob/master/nonebot_plugin_chatgpt_api/chatgpt_api.py) | 使用 API 密钥连接 Chat Completions 接口，可配置模型和服务地址。 |
| [上游 nonebot-plugin-chatgpt](https://github.com/A-kirami/nonebot-plugin-chatgpt#readme) | 项目文档列出了使用 ChatGPT 会话令牌或账号登录的配置。 |

[贡献者](https://github.com/SanJerry007/nonebot-plugin-chatgpt-api/graphs/contributors) · [MIT 许可证](https://github.com/SanJerry007/nonebot-plugin-chatgpt-api/blob/master/LICENSE)

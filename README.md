# NoneBot ChatGPT API Plugin

[English](https://github.com/SanJerry007/nonebot-plugin-chatgpt-api/blob/master/README.md) | [简体中文](https://github.com/SanJerry007/nonebot-plugin-chatgpt-api/blob/master/README_CN.md)

NoneBot2 plugin for multi-turn chat through the OpenAI Chat Completions API, with per-user system prompts and saved conversation recovery.

Mention the bot with a question, then mention it again with a follow-up. Replies appear as text by default. The plugin can also render a Markdown reply as a picture.

## Install from Source

The published PyPI version 1.1.5 logs the plugin configuration at startup, which can expose the API key. From this corrected source checkout, run the following command in your bot's Python environment.

```shell
python -m pip install .
```

Load the plugin with `nonebot.load_plugin("nonebot_plugin_chatgpt_api")` in `bot.py`. Rotate any key exposed in shared logs.

## Configuration

Set `chatgpt_api_key` in your NoneBot2 project's `.env`. To use another Chat Completions endpoint, set `chatgpt_base_url` and `chatgpt_model` to the URL and model supplied by your provider.

| Setting | Default | Purpose |
| --- | --- | --- |
| `chatgpt_model` | `gpt-4o` | Model sent with each request |
| `chatgpt_return_image` | `False` | Render the text reply as an image |
| `chatgpt_cd_time` | `5` | Seconds between messages from one user |
| `chatgpt_timeout_time_chat` | `10` | Minutes of inactivity before a conversation resets |
| `chatgpt_log_chat_history` | `True` | Save conversations locally for recovery |

The plugin also saves API call statistics and system prompts by default. See the [configuration model](https://github.com/SanJerry007/nonebot-plugin-chatgpt-api/blob/master/nonebot_plugin_chatgpt_api/config.py) for all settings and the [localstore documentation](https://github.com/nonebot/plugin-localstore#cache-path) for cache locations.

## Chat Commands

Use the Chinese command text shown below or type `/help` for help. In a group, replace `@bot` with a mention of the bot.

| Command | Action |
| --- | --- |
| `/help` or `/帮助` | Show the available commands |
| `@bot 提示词` | Manage your system prompt |
| `@bot 刷新` | Start a new conversation |
| `@bot 恢复` | Restore your most recently saved conversation |

## Compare NoneBot Chat Plugins

| Plugin | Connection |
| --- | --- |
| [This plugin](https://github.com/SanJerry007/nonebot-plugin-chatgpt-api/blob/master/nonebot_plugin_chatgpt_api/chatgpt_api.py) | Uses an API key with a configurable Chat Completions endpoint and model. |
| [Upstream nonebot-plugin-chatgpt](https://github.com/A-kirami/nonebot-plugin-chatgpt#readme) | Documents ChatGPT session tokens and account login in its configuration. |

[Contributors](https://github.com/SanJerry007/nonebot-plugin-chatgpt-api/graphs/contributors) · [MIT License](https://github.com/SanJerry007/nonebot-plugin-chatgpt-api/blob/master/LICENSE)

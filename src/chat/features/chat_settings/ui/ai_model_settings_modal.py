import discord
from discord import Interaction
from discord.ui import TextInput
from typing import Callable, Awaitable, Dict, Any, List


class ChatModelSelectModal(discord.ui.Modal):
    """只负责选择聊天AI模型的模态框。"""

    def __init__(
        self,
        *,
        title: str,
        current_model: str,
        available_models: List[str],
        on_submit_callback: Callable[[Interaction, Dict[str, Any]], Awaitable[None]],
    ):
        super().__init__(title=title)
        self.on_submit_callback = on_submit_callback

        placeholder_text = f"可用模型: {', '.join(available_models)}"
        if len(placeholder_text) > 100:
            placeholder_text = placeholder_text[:97] + "..."

        self.model_input = TextInput(
            label="聊天AI模型名称",
            placeholder=placeholder_text,
            default=current_model,
            custom_id="ai_model_input",
        )
        self.add_item(self.model_input)

    async def on_submit(self, interaction: Interaction):
        await self.on_submit_callback(
            interaction, {"ai_model": self.model_input.value.strip()}
        )


class SummaryModelSettingsModal(discord.ui.Modal):
    """只负责配置记忆总结接口的模态框。"""

    def __init__(
        self,
        *,
        title: str,
        summary_custom_type: str,
        summary_custom_url: str,
        summary_custom_api_key: str,
        summary_custom_model_name: str,
        on_submit_callback: Callable[[Interaction, Dict[str, Any]], Awaitable[None]],
    ):
        super().__init__(title=title)
        self.on_submit_callback = on_submit_callback

        self.summary_custom_type_input = TextInput(
            label="记忆总结接口类型",
            placeholder="openai（OpenAI兼容）或 gemini（公益站）",
            default=summary_custom_type or "openai",
            required=False,
            custom_id="summary_custom_type_input",
        )
        self.add_item(self.summary_custom_type_input)

        self.summary_custom_url_input = TextInput(
            label="记忆总结接口URL",
            placeholder="OpenAI 兼容地址，如 https://api.xxx.com/v1（gemini 类型可留空）",
            default=summary_custom_url,
            required=False,
            custom_id="summary_custom_url_input",
        )
        self.add_item(self.summary_custom_url_input)

        self.summary_custom_api_key_input = TextInput(
            label="记忆总结API Key",
            placeholder="该接口对应的 key（gemini 类型用公益站 key）",
            default=summary_custom_api_key,
            required=False,
            custom_id="summary_custom_api_key_input",
        )
        self.add_item(self.summary_custom_api_key_input)

        self.summary_custom_model_name_input = TextInput(
            label="记忆总结模型名",
            placeholder="该接口要调用的模型名",
            default=summary_custom_model_name,
            required=False,
            custom_id="summary_custom_model_name_input",
        )
        self.add_item(self.summary_custom_model_name_input)

    async def on_submit(self, interaction: Interaction):
        settings = {
            "summary_custom_type": self.summary_custom_type_input.value.strip().lower(),
            "summary_custom_url": self.summary_custom_url_input.value.strip(),
            "summary_custom_api_key": self.summary_custom_api_key_input.value.strip(),
            "summary_custom_model_name": self.summary_custom_model_name_input.value.strip(),
        }
        await self.on_submit_callback(interaction, settings)

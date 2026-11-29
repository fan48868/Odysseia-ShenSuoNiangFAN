import discord
from discord import Interaction
from discord.ui import TextInput
from typing import Callable, Awaitable, Dict, Any, List


class AIModelSettingsModal(discord.ui.Modal):
    """一个用于选择聊天AI模型与记忆摘要模型的模态框。"""

    def __init__(
        self,
        *,
        title: str,
        current_model: str,
        current_summary_model: str,
        summary_custom_url: str,
        summary_custom_api_key: str,
        summary_custom_model_name: str,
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

        self.summary_model_input = TextInput(
            label="记忆摘要模型名称",
            placeholder=placeholder_text,
            default=current_summary_model,
            custom_id="summary_model_input",
        )
        self.add_item(self.summary_model_input)

        self.summary_custom_url_input = TextInput(
            label="摘要自定义接口URL(可选)",
            placeholder="留空则按摘要模型自动路由",
            default=summary_custom_url,
            required=False,
            custom_id="summary_custom_url_input",
        )
        self.add_item(self.summary_custom_url_input)

        self.summary_custom_api_key_input = TextInput(
            label="摘要自定义API Key(可选)",
            placeholder="留空则按摘要模型自动路由",
            default=summary_custom_api_key,
            required=False,
            custom_id="summary_custom_api_key_input",
        )
        self.add_item(self.summary_custom_api_key_input)

        self.summary_custom_model_name_input = TextInput(
            label="摘要自定义模型名(可选)",
            placeholder="留空则使用摘要模型名称",
            default=summary_custom_model_name,
            required=False,
            custom_id="summary_custom_model_name_input",
        )
        self.add_item(self.summary_custom_model_name_input)

    async def on_submit(self, interaction: Interaction):
        settings = {
            "ai_model": self.model_input.value.strip(),
            "summary_model": self.summary_model_input.value.strip(),
            "summary_custom_url": self.summary_custom_url_input.value.strip(),
            "summary_custom_api_key": self.summary_custom_api_key_input.value.strip(),
            "summary_custom_model_name": self.summary_custom_model_name_input.value.strip(),
        }
        await self.on_submit_callback(interaction, settings)

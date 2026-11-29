# -*- coding: utf-8 -*-

import discord
from discord import Interaction
from discord.ui import TextInput
from typing import Awaitable, Callable, Dict, List, Tuple


class ConfigEditModal(discord.ui.Modal):
    """通用配置编辑模态框：传入若干字段，返回用户输入的字符串值。"""

    def __init__(
        self,
        *,
        title: str,
        fields: List[Tuple[str, str, str]],
        on_submit_callback: Callable[[Interaction, Dict[str, str]], Awaitable[None]],
    ):
        super().__init__(title=title)
        self.on_submit_callback = on_submit_callback
        self._inputs: Dict[str, TextInput] = {}

        for key, label, default in fields:
            text_input = TextInput(
                label=label[:45],
                default=str(default),
                required=True,
                max_length=40,
            )
            self.add_item(text_input)
            self._inputs[key] = text_input

    async def on_submit(self, interaction: Interaction):
        values = {key: text_input.value.strip() for key, text_input in self._inputs.items()}
        await self.on_submit_callback(interaction, values)

# -*- coding: utf-8 -*-
"""AI 模型相关设置流程。

聊天设置面板与 `/更换模型` 斜杠命令共用这里的流程：
- `open_chat_model_select_modal`：聊天设置面板用，选择聊天AI模型（选 custom 时进入自定义模型配置入口）。
- `open_custom_model_config_view`：`/更换模型` 命令用，切到 custom 并直接打开配置页面（含已保存预设）。
- `open_summary_model_settings_modal`：配置记忆总结接口。
"""

from typing import Any, Dict

from discord import Interaction

from src.chat.features.chat_settings.services.chat_settings_service import (
    chat_settings_service,
)
from src.chat.features.chat_settings.ui.ai_model_settings_modal import (
    ChatModelSelectModal,
    SummaryModelSettingsModal,
)
from src.chat.features.chat_settings.ui.custom_model_config_view import (
    CustomModelConfigView,
)


async def open_chat_model_select_modal(interaction: Interaction) -> None:
    """打开聊天模型选择模态框（聊天设置面板的「更换模型」按钮使用）。"""
    service = chat_settings_service
    current_model = await service.get_current_ai_model()
    available_models = service.get_available_ai_models()

    async def modal_callback(
        modal_interaction: Interaction, settings: Dict[str, Any]
    ):
        new_model = (settings.get("ai_model") or "").strip()
        if not new_model:
            await modal_interaction.response.send_message(
                "❌ 没有选择任何模型。", ephemeral=True
            )
            return

        normalized_model = "custom" if new_model.lower() == "custom" else new_model

        # custom 模型：立即切换，并给出自定义模型配置入口
        if normalized_model == "custom":
            await service.set_ai_model("custom")
            view = CustomModelConfigView(
                opener_user_id=modal_interaction.user.id,
                settings_service=service,
            )
            await modal_interaction.response.send_message(
                (
                    "✅ 已切换到 **custom** 聊天模型。\n"
                    "- 聊天模型: `custom`\n"
                    "可以配置 `CUSTOM_MODEL_URL` / `CUSTOM_MODEL_API_KEY` / `CUSTOM_MODEL_NAME`。\n"
                    "`CUSTOM_MODEL_API_KEY` 支持直接填写 key，或填写 `/data/*.json` 文件路径（会自动映射到 `/app/data`）。"
                ),
                view=view,
                ephemeral=True,
            )
            return

        await service.set_ai_model(normalized_model)
        await modal_interaction.response.send_message(
            f"✅ 已成功切换聊天模型。\n- 聊天模型: `{normalized_model}`",
            ephemeral=True,
        )

    modal = ChatModelSelectModal(
        title="更换全局AI模型",
        current_model=current_model,
        available_models=available_models,
        on_submit_callback=modal_callback,
    )
    await interaction.response.send_modal(modal)


async def open_custom_model_config_view(interaction: Interaction) -> None:
    """切换到 custom 并直接打开自定义模型配置页面（预设下拉 + 参数配置入口）。

    `/更换模型` 斜杠命令使用这个入口：跳过“选择全局模型 → 输入 custom”两步，
    直接到达带「选择已保存的预设...」的 custom 配置页面。
    """
    service = chat_settings_service
    await service.set_ai_model("custom")
    view = CustomModelConfigView(
        opener_user_id=interaction.user.id,
        settings_service=service,
    )
    await interaction.response.send_message(
        (
            "✅ 已切换到 **custom** 聊天模型。\n"
            "- 聊天模型: `custom`\n"
            "可以配置 `CUSTOM_MODEL_URL` / `CUSTOM_MODEL_API_KEY` / `CUSTOM_MODEL_NAME`。\n"
            "`CUSTOM_MODEL_API_KEY` 支持直接填写 key，或填写 `/data/*.json` 文件路径（会自动映射到 `/app/data`）。"
        ),
        view=view,
        ephemeral=True,
    )


async def open_summary_model_settings_modal(interaction: Interaction) -> None:
    """打开记忆总结接口配置模态框。"""
    service = chat_settings_service
    summary_custom = await service.get_summary_custom_config()

    async def modal_callback(
        modal_interaction: Interaction, settings: Dict[str, Any]
    ):
        custom_type = (settings.get("summary_custom_type") or "openai").strip().lower()
        if custom_type not in {"openai", "gemini"}:
            custom_type = "openai"
        custom_url = (settings.get("summary_custom_url") or "").strip()
        custom_key = (settings.get("summary_custom_api_key") or "").strip()
        custom_model_name = (settings.get("summary_custom_model_name") or "").strip()
        persisted = await service.set_summary_custom_config(
            custom_type, custom_url, custom_key, custom_model_name
        )

        if custom_type == "gemini":
            note = (
                f"✅ 记忆总结走 Gemini 公益站（`{custom_model_name}`）"
                if custom_model_name
                else "⚠️ 未填模型名，总结将被跳过"
            )
        elif custom_url and custom_key and custom_model_name:
            note = (
                f"✅ 记忆总结自定义端点已保存（`{custom_model_name}`）"
                if persisted
                else "⚠️ 记忆总结自定义端点仅对当前进程生效（`.env` 写入失败）"
            )
        else:
            note = "⚠️ 记忆总结端点未填完整，总结将被跳过"

        await modal_interaction.response.send_message(
            f"✅ 记忆总结接口已更新。\n- {note}",
            ephemeral=True,
        )

    modal = SummaryModelSettingsModal(
        title="记忆总结接口",
        summary_custom_type=summary_custom.get("type", "openai"),
        summary_custom_url=summary_custom.get("base_url", ""),
        summary_custom_api_key=summary_custom.get("api_key", ""),
        summary_custom_model_name=summary_custom.get("model_name", ""),
        on_submit_callback=modal_callback,
    )
    await interaction.response.send_modal(modal)

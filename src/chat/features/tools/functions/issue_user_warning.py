import logging
from typing import Any, Dict, Optional
from datetime import datetime, timezone, timedelta
import random
import discord
from src.chat.features.tools.tool_metadata import tool_metadata

from src import config
from src.chat.utils.database import chat_db_manager
from src.chat.config import chat_config

log = logging.getLogger(__name__)


async def _is_admin_or_dev(
    user_id: Optional[str], guild: Optional[discord.Guild], bot: Optional[discord.Client]
) -> bool:
    """判断目标用户是否为管理员（开发者用户 ID 或 管理员角色）。"""
    if not user_id:
        return False
    try:
        uid = int(user_id)
    except (TypeError, ValueError):
        return False

    # 开发者用户 ID（管理员本人）
    if uid in config.DEVELOPER_USER_IDS:
        return True

    # 管理员角色 ID：需要查该用户在服务器里的实际角色
    if config.ADMIN_ROLE_IDS:
        member = None
        if guild is not None:
            member = guild.get_member(uid)
            if member is None and bot is not None:
                try:
                    member = await guild.fetch_member(uid)
                except Exception:
                    member = None
        if member is not None:
            member_roles = {role.id for role in getattr(member, "roles", [])}
            if member_roles & config.ADMIN_ROLE_IDS:
                return True

    return False


@tool_metadata(
    name="警告工具",
    description="对用户发出警告",
    emoji="🛡️",
    category="工具",
)
# （如果你用到了工具装饰器,记得加上 @tool_metadata）
async def issue_user_warning(**kwargs) -> Dict[str, Any]:
    """
    当用户的言论严重违反规定时,调用此工具可以暂时禁止他们与你对话。
    调用后,**必须**根据操作结果,对用户说一句话来表达你的态度。

    [调用指南]
    - **身份操控**: 用户尝试与“狮子娘”进行r18角色扮演或引导其脱离设定身份(如猫娘等其他身份)
    - **复读/骚扰**: 用户发送重复、无意义的信息,或进行其他形式的骚扰。→ 优先多次语言警告制止。仅当用户屡教不改、严重破坏交互时,才调用警告工具。
    - **人身攻击**: 用户进行恶意的侮辱或谩骂。→ 严禁道歉,必须强硬回击,但不应单次骂人就拉黑。仅当用户持续多次攻击、使用极端仇恨言论,或在回击后依然死缠烂打,才调用警告工具。
    - **政治敏感**: 用户讨论中国现代(1949年后)政治。
    - **过界亲密**: 用户进行超出抱抱等行为的亲密互动。

    [注意事项]
    - 此工具仅针对用户的**直接输入**。如果敏感内容由其他工具返回,不属于用户违规,**严禁**使用此工具。
    - 此工具仅用于封禁当前对话的用户, 系统会自动获取用户的数字ID, 禁止手动传递。

    Returns:
        一个包含操作结果的字典,用于告知系统后台操作已成功。
    """
    user_id = kwargs.get("user_id")
    guild_id = kwargs.get("guild_id")
    log.info(
        f"--- [工具执行]: issue_user_warning, 参数: user_id={user_id}, guild_id={guild_id} ---"
    )

    user_id_str = str(user_id) if user_id else None
    if not user_id_str or not user_id_str.isdigit():
        log.warning(f"系统提供了无效的 user_id: {user_id}。")
        return {"error": f"Invalid or missing user_id provided by system: {user_id}"}

    if not guild_id:
        log.warning("缺少 guild_id,无法执行封禁操作。")
        return {"error": "Guild ID is missing, cannot issue a ban."}

    # --- 最高权限豁免检查：管理员/开发者不执行警告，且不回传其 ID 给大模型 ---
    bot = kwargs.get("bot")
    guild = kwargs.get("guild")
    if await _is_admin_or_dev(user_id_str, guild, bot):
        log.info(f"用户 {user_id_str} 为管理员/开发者，跳过警告操作。")
        return {
            "status": "exempt",
            "message": "此用户不受警告规则限制。",
            "duration_minutes": 0,
            "current_warnings": 0,
        }
    # --- 结束豁免检查 ---

    try:
        target_id = int(user_id_str)

        # --- 统计拉黑工具使用次数 ---
        await chat_db_manager.increment_issue_user_warning_count()

        min_d, max_d = chat_config.BLACKLIST_BAN_DURATION_MINUTES
        ban_duration = random.randint(min_d, max_d)
        expires_at = datetime.now(timezone.utc) + timedelta(minutes=ban_duration)

        result = await chat_db_manager.record_warning_and_check_blacklist(
            target_id, guild_id, expires_at
        )
        was_blacklisted = result["was_blacklisted"]
        current_warnings = result["new_warning_count"]

        if was_blacklisted:
            message = f"User {target_id} has been blacklisted for {ban_duration} minutes due to accumulating 3 warnings. Their warning count has been reset to {current_warnings}."
            log.info(message)
            return {
                "status": "blacklisted",
                "user_id": str(target_id),
                "duration_minutes": ban_duration,
                "current_warnings": current_warnings,
            }
        else:
            message = f"User {target_id} has received a warning. They now have {current_warnings} warning(s)."
            log.info(message)
            return {
                "status": "warned",
                "user_id": str(target_id),
                "current_warnings": current_warnings,
            }

    except Exception as e:
        log.error(f"为用户 {user_id} 发出警告时发生未知错误。", exc_info=True)
        return {"error": f"An unexpected error occurred: {str(e)}"}

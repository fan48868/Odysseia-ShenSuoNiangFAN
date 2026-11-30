# -*- coding: utf-8 -*-
"""长文本分页工具（用于 Discord 消息/Embed 的长度限制）。"""

from typing import List


def split_text_into_pages(text: str, max_chars: int) -> List[str]:
    """按行优先把文本拆成每页不超过 max_chars 的页面列表。

    - 优先在行边界切分，只有单行本身超长时才会硬切；
    - 空文本返回 [""]；
    """
    if max_chars <= 0:
        raise ValueError("分页长度必须大于 0。")

    if text == "":
        return [""]

    pages: List[str] = []
    current_chunks: List[str] = []
    current_len = 0

    for segment in text.splitlines(keepends=True) or [text]:
        if len(segment) <= max_chars:
            if current_len + len(segment) <= max_chars:
                current_chunks.append(segment)
                current_len += len(segment)
            else:
                if current_chunks:
                    pages.append("".join(current_chunks))
                current_chunks = [segment]
                current_len = len(segment)
            continue

        if current_chunks:
            pages.append("".join(current_chunks))
            current_chunks = []
            current_len = 0

        start = 0
        while start < len(segment):
            chunk = segment[start : start + max_chars]
            start += max_chars

            if len(chunk) == max_chars:
                pages.append(chunk)
            else:
                current_chunks = [chunk]
                current_len = len(chunk)

    if current_chunks or not pages:
        pages.append("".join(current_chunks))

    return pages

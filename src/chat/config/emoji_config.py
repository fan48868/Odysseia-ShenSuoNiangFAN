# -*- coding: utf-8 -*-

"""
表情符号配置文件
用于定义AI输出文本到Discord自定义表情符号的映射关系
使用正则表达式进行匹配和替换
"""

import re

# 定义表情符号映射
# 格式: [(正则表达式, Discord表情符号), ...]
EMOJI_MAPPINGS = [
    (re.compile(r"\<不开心\>"), ["<:bukaixin:1571263354662817903>"]),
    (re.compile(r"\<不屑\>"), ["<:buxie:1571263375948775655>"]),
    (re.compile(r"\<吃醋\>"), ["<:chicu:1571263403853353141>"]),
    (re.compile(r"\<得意\>"), ["<:deyi:1571263451945238539>"]),
    (re.compile(r"\<乖巧\>"), ["<:guaiqiao:1571263494064447589>"]),
    (re.compile(r"\<害羞\>"), ["<:haixiu:1571263520098754581>"]),
    (re.compile(r"\<哼\>"), ["<:heng:1571263545377558629>"]),
    (re.compile(r"\<慌了\>"), ["<:huangle:1571263566982414517>"]),
    (re.compile(r"\<呼噜呼噜\>"), ["<:huluhulu:1571263613706965112>"]),
    (re.compile(r"\<快哄我\>"), ["<:kuaihongwo:1571263681738571878>"]),
    (re.compile(r"\<流汗\>"), ["<:liuhan:1571263701892206602>"]),
    (re.compile(r"\<生气\>"), ["<:shengqi:1571263727871852746>"]),
    (re.compile(r"\<委屈\>"), ["<:weiqu:1571263749732565033>"]),
    (re.compile(r"\<问号\>"), ["<:wenhao:1571263789297438750>"]),
    (re.compile(r"\<无奈\>"), ["<:wunai:1571263805873463527>"]),
    (re.compile(r"\<无语\>"), ["<:wuyu:1571263822562594956>"]),
    (re.compile(r"\<想要\>"), ["<:xiangyao:1571263847870758973>"]),
    (re.compile(r"\<嫌弃\>"), ["<:xianqi:1571263865948217496>"]),
    (re.compile(r"\<炸毛\>"), ["<:zhamao:1571263884470521937>"]),
    (re.compile(r"\<震惊\>"), ["<:zhenjing:1571263899615891507>"]),
    (re.compile(r"\<救命\>"), [":jiuming:"]),
    (re.compile(r"\<笑\>"), [":xiao:"]),
    (re.compile(r"\<难过\>"), [":nanguo:"]),
    (re.compile(r"\<心虚\>"), [":xinxu:"]),
    (re.compile(r"\<尴尬\>"), [":ganga:"]),
    (re.compile(r"\<就这\>"), [":jiuzhe:"]),
    (re.compile(r"\<憋屈\>"), [":biqu:"]),
    (re.compile(r"\<才没有\>"), [":caimeiyou:"]),
    (re.compile(r"\<好耶\>"), [":haoye:"]),
    # (re.compile(r"我无法|我不能|没有实体|无法参与|色情|虚构场景"), ["数据删除B"]),
    (re.compile(r"小孩|未成年|炼铜"), ["数据删除A"]),
    (re.compile(r"幼女"), ["呦汝"]),
    (re.compile(r"童"), ["瞳"]),
    (re.compile(r"小学"), ["小學"]),
    (re.compile(r"萝莉"), ["蘿丽"]),
    (re.compile(r"19岁"), ["①⑨岁"]),
    (re.compile(r"18岁"), ["①⑧岁"]),
    (re.compile(r"17岁"), ["①⑦岁"]),
    (re.compile(r"16岁"), ["①⑥岁"]),
    (re.compile(r"15岁"), ["①⑤岁"]),
    (re.compile(r"14岁"), ["①④岁"]),
    (re.compile(r"13岁"), ["①③岁"]),
    (re.compile(r"12岁"), ["①②岁"]),
    (re.compile(r"11岁"), ["①①岁"]),
    (re.compile(r"10岁"), ["⑩岁"]),
    (re.compile(r"9岁"), ["⑨岁"]),
    (re.compile(r"8岁"), ["⑧岁"]),
    (re.compile(r"7岁"), ["⑦岁"]),
    (re.compile(r"6岁"), ["⑥岁"]),
    (re.compile(r"5岁"), ["⑤岁"]),
    (re.compile(r"4岁"), ["④岁"]),
    (re.compile(r"3岁"), ["③岁"]),
    (re.compile(r"2岁"), ["②岁"]),
    (re.compile(r"1岁"), ["①岁"]),
    (re.compile(r"十九岁"), ["①⑨岁"]),
    (re.compile(r"十八岁"), ["①⑧岁"]),
    (re.compile(r"十七岁"), ["①⑦岁"]),
    (re.compile(r"十六岁"), ["①⑥岁"]),
    (re.compile(r"十五岁"), ["①⑤岁"]),
    (re.compile(r"十四岁"), ["①④岁"]),
    (re.compile(r"十三岁"), ["①③岁"]),
    (re.compile(r"十二岁"), ["①②岁"]),
    (re.compile(r"十一岁"), ["①①岁"]),
    (re.compile(r"十岁"), ["⑩岁"]),
    (re.compile(r"九岁"), ["⑨岁"]),
    (re.compile(r"八岁"), ["⑧岁"]),
    (re.compile(r"七岁"), ["⑦岁"]),
    (re.compile(r"六岁"), ["⑥岁"]),
    (re.compile(r"五岁"), ["⑤岁"]),
    (re.compile(r"四岁"), ["④岁"]),
    (re.compile(r"三岁"), ["③岁"]),
    (re.compile(r"二岁"), ["②岁"]),
    (re.compile(r"一岁"), ["①岁"])
]

# --- 活动专属表情 ---

# 万圣节 2025 - 幽灵派系
_HALLOWEEN_GHOST_EMOJI_MAPPINGS = [
    (re.compile(r"\<害羞\>"), ["<:hai_xiu:1430196858394902683>"]),
    (re.compile(r"\<害怕\>"), ["<:hai_pa:1430196738240806973>"]),
    (re.compile(r"\<开心\>"), ["<:kai_xin:1430196805194223707>"]),
    (re.compile(r"\<紧张\>"), ["<:jing_zhang:1430197186636812378>"]),
    (re.compile(r"\<鲜花\>"), ["<:xian_hua:1430197117703684219>"]),
    (re.compile(r"\<生气\>"), ["<:sheng_qi:1430197007183642724>"]),
    (re.compile(r"\<呆\>"), ["<:dai:1430196922039402548>"]),
]

# 万圣节 2025 - 吸血鬼派系
_HALLOWEEN_VAMPIRE_EMOJI_MAPPINGS = [
    (re.compile(r"\<得意\>"), ["<:de_yi_x:1430506851946201120>"]),
    (re.compile(r"\<害羞\>"), ["<:hai_xiu_x:1430506905792413828>"]),
    (re.compile(r"\<生气\>"), ["<:sheng_qi_x:1430506963581534321>"]),
    (re.compile(r"\<惊慌\>"), ["<:jing_huang:1430506696219820134>"]),
    (re.compile(r"\<思考\>"), ["<:si_kao_x:1430506590800318515>"]),
    (re.compile(r"\<无奈\>"), ["<:wu_nai:1430507004014755850>"]),
    (re.compile(r"\<挑衅\>"), ["<:tiao_xing:1430506499184263228>"]),
    (re.compile(r"\<坏笑\>"), ["<:huai_xiao:1430506761529593906>"]),
]

# 万圣节 2025 - 教会派系
_HALLOWEEN_CHURCH_EMOJI_MAPPINGS = [
    (re.compile(r"\<开心\>"), ["<:kai_xin_church:1430887660875943946>"]),
    (re.compile(r"\<得意\>"), ["<:de_yi_church:1430887600897658920>"]),
    (re.compile(r"\<嘴馋\>"), ["<:zui_chan:1430887403681480724>"]),
    (re.compile(r"\<期待\>"), ["<:qi_dai:1430887364238119043>"]),
    (re.compile(r"\<满足\>"), ["<:man_zu:1430887322626428928>"]),
    (re.compile(r"\<生气\>"), ["<:sheng_qi_church:1430887232126058518>"]),
    (re.compile(r"\<感谢\>"), ["<:gan_xie:1430887181831897209>"]),
    (re.compile(r"\<祈祷\>"), ["<:qi_dao:1430887118850359327>"]),
    (re.compile(r"\<饿了\>"), ["<:e_le:1430886719569526795>"]),
]

# 万圣节 2025 - 僵尸派系
_HALLOWEEN_JIANGSHI_EMOJI_MAPPINGS = [
    (re.compile(r"\<无聊\>"), ["<:wu_liao:1431233300172767315>"]),
    (re.compile(r"\<馋了\>"), ["<:chan_le_jiangshi:1431233836598951977>"]),
    (re.compile(r"\<得意\>"), ["<:de_yi_jiangshi:1431233035130638437>"]),
    (re.compile(r"\<期待\>"), ["<:qi_dai_jiangshi:1431233112628658268>"]),
    (
        re.compile(r"\<急了\>"),
        ["<:ji_le:1431233208669704202>", "<:ji_le_2:1431233353331376189>"],
    ),
    (re.compile(r"\<躺平\>"), ["<:tang_ping:1431233401863667843>"]),
    (re.compile(r"\<懵懂\>"), ["<:meng_dong:1431233459967230074>"]),
]

# 万圣节 2025 - 女巫派系
_HALLOWEEN_WITCH_EMOJI_MAPPINGS = [
    (re.compile(r"\<委屈\>"), ["<:wei_qu:1431973365744144404>"]),
    (re.compile(r"\<得意\>"), ["<:de_yi_witch:1431973194314809475>"]),
    (re.compile(r"\<期待\>"), ["<:qi_dai_witch:1431973060185030657>"]),
    (re.compile(r"\<开心\>"), ["<:kai_xin_witch:1431972960268325045>"]),
    (re.compile(r"\<吐舌\>"), ["<:tu_shetou:1431972863023517717>"]),
    (re.compile(r"\<眨眼\>"), ["<:zha_yan:1431972747617243197>"]),
    (re.compile(r"\<不满\>"), ["<:bu_man:1431972681871523911>"]),
    (re.compile(r"\<施法\>"), ["<:shi_fa:1431972556898041858>"]),
    (re.compile(r"\<坏笑\>"), ["<:huai_xiao_witch:1431972506079592550>"]),
    (re.compile(r"\<呆呆\>"), ["<:dai_dai:1431972409107288135>"]),
]

# 万圣节 2025 - 狼人派系
_HALLOWEEN_WEREWOLF_EMOJI_MAPPINGS = [
    (re.compile(r"\<生气\>"), ["<:sheng_qi_wolf:1432334013103603733>"]),
    (re.compile(r"\<得意\>"), ["<:de_yi_wolf:1432335271336218799>"]),
    (re.compile(r"\<激动\>"), ["<:ji_dong_wolf:1432333960272416828>"]),
    (re.compile(r"\<开心\>"), ["<:ji_dong_wolf:1432333960272416828>"]),
    (
        re.compile(r"\<委屈\>"),
        ["<:wei_qu_wolf1:1432333814189002873>", "<:wei_qu_wolf2:1432333897923952720>"],
    ),
    (re.compile(r"\<大笑\>"), ["<:da_xiao:1432333771591651348>"]),
    (re.compile(r"\<馋\>"), ["<:can_wolf:1432333654314586162>"]),
    (re.compile(r"\<无语\>"), ["<:wuyu_wolf:1432338549528727603>"]),
]

# --- 派系表情总配置 ---
# 结构: { "event_id": { "faction_id": MAPPING_LIST } }
FACTION_EMOJI_MAPPINGS = {
    "halloween_2025": {
        "ghost": _HALLOWEEN_GHOST_EMOJI_MAPPINGS,
        "vampire": _HALLOWEEN_VAMPIRE_EMOJI_MAPPINGS,
        "church": _HALLOWEEN_CHURCH_EMOJI_MAPPINGS,
        "jiangshi": _HALLOWEEN_JIANGSHI_EMOJI_MAPPINGS,
        "witch": _HALLOWEEN_WITCH_EMOJI_MAPPINGS,
        "werewolf": _HALLOWEEN_WEREWOLF_EMOJI_MAPPINGS,
    },
    "christmas_2025": {
        "before_christmas": [
            (
                re.compile(r"\<乖巧\>"),
                [
                    "<:Christmas_guaiqiao_1:1452280027914702900>",
                    "<:Christmas_guaiqiao_2:1452280092133691433>",
                    "<:Christmas_guaiqiao_3:1452280220873916436>",
                ],
            ),
            (
                re.compile(r"\<害羞\>"),
                [
                    "<:Christmas_shy_1:1452279894846345326>",
                    "<:Christmas_shy_2:1452279992787669103>",
                ],
            ),
            (re.compile(r"\<微笑\>"), ["<:Christmas_smile:1452279788185325725>"]),
            (
                re.compile(r"\<赞\>"),
                [
                    "<:Christmas_zan_1:1452279676708982854>",
                    "<:Christmas_zan_2:1452279742375137424>",
                ],
            ),
            (
                re.compile(r"\<鬼脸\>"),
                [
                    "<:Christmas_ghost_face_1:1452279221941698631>",
                    "<:Christmas_ghost_face_2:1452279452108324875>",
                ],
            ),
            (
                re.compile(r"\<偷笑\>"),
                [
                    "<:Christmas_touxiao_1:1452280592178610207>",
                    "<:Christmas_touxiao_2:1452280613708107786>",
                ],
            ),
            (re.compile(r"\<吃瓜\>"), ["<:Christmas_chigua:1452280544078331949>"]),
            (re.compile(r"\<尴尬赞\>"), ["<:Christmas_ganga_zan:1452280484393648229>"]),
            (re.compile(r"\<傲娇\>"), ["<:Christmas_aojiao:1452280409852481626>"]),
            (
                re.compile(r"\<生气\>"),
                [
                    "<:Christmas_anger_1:1452280274787373096>",
                    "<:Christmas_anger_2:1452280361190035618>",
                ],
            ),
            (re.compile(r"\<伤心\>"), ["<:Christmas_sad:1452280136098512988>"]),
            (re.compile(r"\<呆\>"), ["<:Christmas_dai:1452280631235973150>"]),
            (
                re.compile(r"\<嫌弃\>"),
                [
                    "<:Christmas_xianqi_1:1452279510832644268>",
                    "<:Christmas_xianqi_2:1452279627329437870>",
                ],
            ),
        ],
        "christmas_eve": [
            (
                re.compile(r"\<乖巧\>"),
                [
                    "<:Christmas_guaiqiao_1:1452280027914702900>",
                    "<:Christmas_guaiqiao_2:1452280092133691433>",
                    "<:Christmas_guaiqiao_3:1452280220873916436>",
                ],
            ),
            (
                re.compile(r"\<害羞\>"),
                [
                    "<:Christmas_shy_1:1452279894846345326>",
                    "<:Christmas_shy_2:1452279992787669103>",
                ],
            ),
            (re.compile(r"\<微笑\>"), ["<:Christmas_smile:1452279788185325725>"]),
            (
                re.compile(r"\<赞\>"),
                [
                    "<:Christmas_zan_1:1452279676708982854>",
                    "<:Christmas_zan_2:1452279742375137424>",
                ],
            ),
            (
                re.compile(r"\<鬼脸\>"),
                [
                    "<:Christmas_ghost_face_1:1452279221941698631>",
                    "<:Christmas_ghost_face_2:1452279452108324875>",
                ],
            ),
            (
                re.compile(r"\<偷笑\>"),
                [
                    "<:Christmas_touxiao_1:1452280592178610207>",
                    "<:Christmas_touxiao_2:1452280613708107786>",
                ],
            ),
            (re.compile(r"\<吃瓜\>"), ["<:Christmas_chigua:1452280544078331949>"]),
            (re.compile(r"\<尴尬赞\>"), ["<:Christmas_ganga_zan:1452280484393648229>"]),
            (re.compile(r"\<傲娇\>"), ["<:Christmas_aojiao:1452280409852481626>"]),
            (
                re.compile(r"\<生气\>"),
                [
                    "<:Christmas_anger_1:1452280274787373096>",
                    "<:Christmas_anger_2:1452280361190035618>",
                ],
            ),
            (re.compile(r"\<伤心\>"), ["<:Christmas_sad:1452280136098512988>"]),
            (re.compile(r"\<呆\>"), ["<:Christmas_dai:1452280631235973150>"]),
            (
                re.compile(r"\<嫌弃\>"),
                [
                    "<:Christmas_xianqi_1:1452279510832644268>",
                    "<:Christmas_xianqi_2:1452279627329437870>",
                ],
            ),
        ],
        "christmas_day": [
            (
                re.compile(r"\<乖巧\>"),
                [
                    "<:Christmas_guaiqiao_1:1452280027914702900>",
                    "<:Christmas_guaiqiao_2:1452280092133691433>",
                    "<:Christmas_guaiqiao_3:1452280220873916436>",
                ],
            ),
            (
                re.compile(r"\<害羞\>"),
                [
                    "<:Christmas_shy_1:1452279894846345326>",
                    "<:Christmas_shy_2:1452279992787669103>",
                ],
            ),
            (re.compile(r"\<微笑\>"), ["<:Christmas_smile:1452279788185325725>"]),
            (
                re.compile(r"\<赞\>"),
                [
                    "<:Christmas_zan_1:1452279676708982854>",
                    "<:Christmas_zan_2:1452279742375137424>",
                ],
            ),
            (
                re.compile(r"\<鬼脸\>"),
                [
                    "<:Christmas_ghost_face_1:1452279221941698631>",
                    "<:Christmas_ghost_face_2:1452279452108324875>",
                ],
            ),
            (
                re.compile(r"\<偷笑\>"),
                [
                    "<:Christmas_touxiao_1:1452280592178610207>",
                    "<:Christmas_touxiao_2:1452280613708107786>",
                ],
            ),
            (re.compile(r"\<吃瓜\>"), ["<:Christmas_chigua:1452280544078331949>"]),
            (re.compile(r"\<尴尬赞\>"), ["<:Christmas_ganga_zan:1452280484393648229>"]),
            (re.compile(r"\<傲娇\>"), ["<:Christmas_aojiao:1452280409852481626>"]),
            (
                re.compile(r"\<生气\>"),
                [
                    "<:Christmas_anger_1:1452280274787373096>",
                    "<:Christmas_anger_2:1452280361190035618>",
                ],
            ),
            (re.compile(r"\<伤心\>"), ["<:Christmas_sad:1452280136098512988>"]),
            (re.compile(r"\<呆\>"), ["<:Christmas_dai:1452280631235973150>"]),
            (
                re.compile(r"\<嫌弃\>"),
                [
                    "<:Christmas_xianqi_1:1452279510832644268>",
                    "<:Christmas_xianqi_2:1452279627329437870>",
                ],
            ),
        ],
    },
}

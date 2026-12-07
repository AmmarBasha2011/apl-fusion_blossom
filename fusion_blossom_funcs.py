"""مولّد تلقائياً — مكتبة fusion_blossom لـ APL.

مكتبة fusion_blossom للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fusion_blossom، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FUSION_BLOSSOM_FUNCS = {
    "فوسيون_بلوسوم_فوسيون_بلوسوم_اوتو_فيسواليز_بيانات_فيلينام": "fusion_blossom.fusion_blossom.auto_visualize_data_filename",
    "فوسيون_بلوسوم_فوسيون_بلوسوم_برينت_فيسواليز_لينك": "fusion_blossom.fusion_blossom.print_visualize_link",
    "فوسيون_بلوسوم_فوسيون_بلوسوم_برينت_فيسواليز_لينك_ويث_باراميتيرس": "fusion_blossom.fusion_blossom.print_visualize_link_with_parameters",
    "فوسيون_بلوسوم_فوسيون_بلوسوم_ستاتيك_فيسواليز_بيانات_فيلينام": "fusion_blossom.fusion_blossom.static_visualize_data_filename",
    "فوسيون_بلوسوم_فوسيون_بلوسوم_سينتير_بوسيتيونس": "fusion_blossom.fusion_blossom.center_positions",
    "فوسيون_بلوسوم_فوسيون_بلوسوم_ويغت_من_ب": "fusion_blossom.fusion_blossom.weight_of_p",
}

FUSION_BLOSSOM_CONSTS = {
}

IMPORT_MODULES = ['fusion_blossom', 'fusion_blossom.fusion_blossom']
IMPORT_CHECK = r"(?<![\w.])(?:fusion_blossom)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FUSION_BLOSSOM_HELP = [
    "# fusion_blossom - مكتبة fusion_blossom للغة APL",
]

_FUSION_BLOSSOM_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fusion_blossom_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FUSION_BLOSSOM_CONSTS:
        return FUSION_BLOSSOM_CONSTS[word]
    if word in FUSION_BLOSSOM_FUNCS:
        return FUSION_BLOSSOM_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FUSION_BLOSSOM_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FUSION_BLOSSOM_TOKEN.sub(_fusion_blossom_replace, text)

"""مولّد تلقائياً — مكتبة crayons لـ APL.

مكتبة crayons للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية crayons، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRAYONS_FUNCS = {
    "كريونس_ديسابل": "crayons.disable",
    "كريونس_ريبلاك_كولورس": "crayons.replace_colors",
    "كريونس_ريسيت_ريبلاك_كولورس": "crayons.reset_replace_colors",
    "كريونس_عشوائي": "crayons.random",
    "كريونس_كلين": "crayons.clean",
    "كريونس_كولوريد_نص": "crayons.ColoredString",
    "كريونس_ينابل": "crayons.enable",
}

CRAYONS_CONSTS = {
    "كريونس_PY3": "crayons.PY3",
    "كريونس_ديسابل_COLOR": "crayons.DISABLE_COLOR",
}

IMPORT_MODULES = ['crayons']
IMPORT_CHECK = r"(?<![\w.])(?:crayons)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRAYONS_HELP = [
    "# crayons - مكتبة crayons للغة APL",
]

_CRAYONS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _crayons_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRAYONS_CONSTS:
        return CRAYONS_CONSTS[word]
    if word in CRAYONS_FUNCS:
        return CRAYONS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRAYONS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRAYONS_TOKEN.sub(_crayons_replace, text)

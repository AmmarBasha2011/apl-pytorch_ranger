"""مولّد تلقائياً — مكتبة pytorch_ranger لـ APL.

مكتبة pytorch_ranger للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytorch_ranger، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTORCH_RANGER_FUNCS = {
    "بيتورتش_رانجير_رانجير_913_A_رانجير_VA": "pytorch_ranger.ranger913A.RangerVA",
    "بيتورتش_رانجير_رانجير_913_A_رانجير_VA_ستيب": "pytorch_ranger.ranger913A.RangerVA.step",
    "بيتورتش_رانجير_رانجير_رانجير": "pytorch_ranger.ranger.Ranger",
    "بيتورتش_رانجير_رانجير_رانجير_ستيب": "pytorch_ranger.ranger.Ranger.step",
    "بيتورتش_رانجير_رانجيرقه_رانجير_QH": "pytorch_ranger.rangerqh.RangerQH",
    "بيتورتش_رانجير_رانجيرقه_رانجير_QH_ستيب": "pytorch_ranger.rangerqh.RangerQH.step",
}

PYTORCH_RANGER_CONSTS = {
}

IMPORT_MODULES = ['pytorch_ranger', 'pytorch_ranger.ranger', 'pytorch_ranger.ranger913A', 'pytorch_ranger.rangerqh']
IMPORT_CHECK = r"(?<![\w.])(?:pytorch_ranger)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTORCH_RANGER_HELP = [
    "# pytorch_ranger - مكتبة pytorch_ranger للغة APL",
]

_PYTORCH_RANGER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytorch_ranger_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTORCH_RANGER_CONSTS:
        return PYTORCH_RANGER_CONSTS[word]
    if word in PYTORCH_RANGER_FUNCS:
        return PYTORCH_RANGER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTORCH_RANGER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTORCH_RANGER_TOKEN.sub(_pytorch_ranger_replace, text)

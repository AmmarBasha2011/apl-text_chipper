"""مولّد تلقائياً — مكتبة text_chipper لـ APL.

مكتبة text_chipper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية text_chipper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TEXT_CHIPPER_FUNCS = {
    "مكتبة_نص_تدفق_تكرار": "text_chipper.TextStreamIter",
    "مكتبة_نص_تشيبير": "text_chipper.TextChipper",
    "مكتبة_نص_تشيبير_عدد_توكينس": "text_chipper.TextChipper.count_tokens",
    "مكتبة_نص_تشيبير_فروم_بريترينيد": "text_chipper.TextChipper.from_pretrained",
    "مكتبة_نص_تشيبير_فروم_فيليس": "text_chipper.TextChipper.from_files",
    "مكتبة_نص_تشيبير_فروم_ملف": "text_chipper.TextChipper.from_file",
    "مكتبة_نص_تشيبير_فروم_ملف_تدفق": "text_chipper.TextChipper.from_file_stream",
    "مكتبة_نص_تشيبير_مقطع": "text_chipper.TextChipper.chunk",
    "مكتبة_نص_تشيبير_مقطع_باتش": "text_chipper.TextChipper.chunk_batch",
    "مكتبة_نص_تشيبير_نورماليز": "text_chipper.TextChipper.normalize",
    "مكتبة_نص_مقطع": "text_chipper.TextChunk",
    "مكتبة_نص_مقطع_إلى_قاموس": "text_chipper.TextChunk.to_dict",
}

TEXT_CHIPPER_CONSTS = {
}

IMPORT_MODULES = ['text_chipper']
IMPORT_CHECK = r"(?<![\w.])(?:text_chipper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TEXT_CHIPPER_HELP = [
    "# text_chipper - مكتبة text_chipper للغة APL",
]

_TEXT_CHIPPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _text_chipper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TEXT_CHIPPER_CONSTS:
        return TEXT_CHIPPER_CONSTS[word]
    if word in TEXT_CHIPPER_FUNCS:
        return TEXT_CHIPPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TEXT_CHIPPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TEXT_CHIPPER_TOKEN.sub(_text_chipper_replace, text)

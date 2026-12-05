"""مولّد تلقائياً — مكتبة django_mathfilters لـ APL.

مكتبة mathfilters للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mathfilters، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_MATHFILTERS_FUNCS = {
    "ماثفيلتيرس_تيمبلاتيتاجس_ماثفيلتيرس_ابسولوت": "mathfilters.templatetags.mathfilters.absolute",
    "ماثفيلتيرس_تيمبلاتيتاجس_ماثفيلتيرس_اديتيون": "mathfilters.templatetags.mathfilters.addition",
    "ماثفيلتيرس_تيمبلاتيتاجس_ماثفيلتيرس_ديف": "mathfilters.templatetags.mathfilters.div",
    "ماثفيلتيرس_تيمبلاتيتاجس_ماثفيلتيرس_سوب": "mathfilters.templatetags.mathfilters.sub",
    "ماثفيلتيرس_تيمبلاتيتاجس_ماثفيلتيرس_فاليد_نوميريك": "mathfilters.templatetags.mathfilters.valid_numeric",
    "ماثفيلتيرس_تيمبلاتيتاجس_ماثفيلتيرس_مود": "mathfilters.templatetags.mathfilters.mod",
    "ماثفيلتيرس_تيمبلاتيتاجس_ماثفيلتيرس_مول": "mathfilters.templatetags.mathfilters.mul",
    "ماثفيلتيرس_تيمبلاتيتاجس_ماثفيلتيرس_هاندل_عشري_ديسيمال_توافيق": "mathfilters.templatetags.mathfilters.handle_float_decimal_combinations",
    "ماثفيلتيرس_تيمبلاتيتاجس_ماثفيلتيرس_ينتديف": "mathfilters.templatetags.mathfilters.intdiv",
}

DJANGO_MATHFILTERS_CONSTS = {
}

IMPORT_MODULES = ['mathfilters', 'mathfilters.templatetags.mathfilters']
IMPORT_CHECK = r"(?<![\w.])(?:mathfilters)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_MATHFILTERS_HELP = [
    "# django_mathfilters - مكتبة mathfilters للغة APL",
]

_DJANGO_MATHFILTERS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_mathfilters_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_MATHFILTERS_CONSTS:
        return DJANGO_MATHFILTERS_CONSTS[word]
    if word in DJANGO_MATHFILTERS_FUNCS:
        return DJANGO_MATHFILTERS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_MATHFILTERS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_MATHFILTERS_TOKEN.sub(_django_mathfilters_replace, text)

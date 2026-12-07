"""مولّد تلقائياً — مكتبة faker_e164 لـ APL.

مكتبة faker_e164 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية faker_e164، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FAKER_E164_FUNCS = {
    "فاكير_ي_164_بروفيديرس_E_164_بروفيدير": "faker_e164.providers.E164Provider",
    "فاكير_ي_164_بروفيديرس_E_164_بروفيدير_ساف_ي_164": "faker_e164.providers.E164Provider.safe_e164",
    "فاكير_ي_164_بروفيديرس_E_164_بروفيدير_فاليد_ي_164_فون_رقم": "faker_e164.providers.E164Provider.valid_e164_phone_number",
    "فاكير_ي_164_بروفيديرس_E_164_بروفيدير_ي_164": "faker_e164.providers.E164Provider.e164",
    "فاكير_ي_164_بروفيديرس_E_164_بروفيدير_ينفاليد_ي_164_فون_رقم": "faker_e164.providers.E164Provider.invalid_e164_phone_number",
}

FAKER_E164_CONSTS = {
}

IMPORT_MODULES = ['faker_e164', 'faker_e164.providers']
IMPORT_CHECK = r"(?<![\w.])(?:faker_e164)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FAKER_E164_HELP = [
    "# faker_e164 - مكتبة faker_e164 للغة APL",
]

_FAKER_E164_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _faker_e164_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FAKER_E164_CONSTS:
        return FAKER_E164_CONSTS[word]
    if word in FAKER_E164_FUNCS:
        return FAKER_E164_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FAKER_E164_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FAKER_E164_TOKEN.sub(_faker_e164_replace, text)

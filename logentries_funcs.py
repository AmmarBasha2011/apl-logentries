"""مولّد تلقائياً — مكتبة logentries لـ APL.

مكتبة logentries للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية logentries، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOGENTRIES_FUNCS = {
    "لوجينتريس_هيلبيرس_إلى_ونيكود": "logentries.helpers.to_unicode",
    "لوجينتريس_هيلبيرس_إنشاء_كويوي": "logentries.helpers.create_queue",
    "لوجينتريس_هيلبيرس_إنشاء_ونيكود": "logentries.helpers.create_unicode",
    "لوجينتريس_هيلبيرس_تشيك_توكين": "logentries.helpers.check_token",
    "لوجينتريس_هيلبيرس_هل_ونيكود": "logentries.helpers.is_unicode",
    "لوجينتريس_وتيلس_TLS_سوكيت_ابيندير": "logentries.utils.TLSSocketAppender",
    "لوجينتريس_وتيلس_TLS_سوكيت_ابيندير_افتح_كونيكتيون": "logentries.utils.TLSSocketAppender.open_connection",
    "لوجينتريس_وتيلس_بلين_نص_سوكيت_ابيندير": "logentries.utils.PlainTextSocketAppender",
    "لوجينتريس_وتيلس_بلين_نص_سوكيت_ابيندير_أغلق_كونيكتيون": "logentries.utils.PlainTextSocketAppender.close_connection",
    "لوجينتريس_وتيلس_بلين_نص_سوكيت_ابيندير_افتح_كونيكتيون": "logentries.utils.PlainTextSocketAppender.open_connection",
    "لوجينتريس_وتيلس_بلين_نص_سوكيت_ابيندير_ريوبين_كونيكتيون": "logentries.utils.PlainTextSocketAppender.reopen_connection",
    "لوجينتريس_وتيلس_بلين_نص_سوكيت_ابيندير_شغّل": "logentries.utils.PlainTextSocketAppender.run",
    "لوجينتريس_وتيلس_بلين_نص_سوكيت_ابيندير_يمبتي": "logentries.utils.PlainTextSocketAppender.empty",
    "لوجينتريس_وتيلس_دبج": "logentries.utils.dbg",
    "لوجينتريس_وتيلس_لوجينتريس_هاندلير": "logentries.utils.LogentriesHandler",
    "لوجينتريس_وتيلس_لوجينتريس_هاندلير_أغلق": "logentries.utils.LogentriesHandler.close",
    "لوجينتريس_وتيلس_لوجينتريس_هاندلير_فلوش": "logentries.utils.LogentriesHandler.flush",
    "لوجينتريس_وتيلس_لوجينتريس_هاندلير_يميت": "logentries.utils.LogentriesHandler.emit",
}

LOGENTRIES_CONSTS = {
    "لوجينتريس_وتيلس_LE": "logentries.utils.LE",
    "لوجينتريس_وتيلس_LE_API_افتراضي": "logentries.utils.LE_API_DEFAULT",
    "لوجينتريس_وتيلس_LE_PORT_افتراضي": "logentries.utils.LE_PORT_DEFAULT",
    "لوجينتريس_وتيلس_LE_TLS_PORT_افتراضي": "logentries.utils.LE_TLS_PORT_DEFAULT",
    "لوجينتريس_وتيلس_LINE_SEP": "logentries.utils.LINE_SEP",
    "لوجينتريس_وتيلس_MAX_DELAY": "logentries.utils.MAX_DELAY",
    "لوجينتريس_وتيلس_MIN_DELAY": "logentries.utils.MIN_DELAY",
    "لوجينتريس_وتيلس_QUEUE_SIZE": "logentries.utils.QUEUE_SIZE",
    "لوجينتريس_وتيلس_فيرسيون": "logentries.utils.VERSION",
    "لوجينتريس_وتيلس_ينفاليد_TOKEN": "logentries.utils.INVALID_TOKEN",
}

IMPORT_MODULES = ['logentries', 'logentries.helpers', 'logentries.utils']
IMPORT_CHECK = r"(?<![\w.])(?:logentries)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOGENTRIES_HELP = [
    "# logentries - مكتبة logentries للغة APL",
]

_LOGENTRIES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _logentries_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOGENTRIES_CONSTS:
        return LOGENTRIES_CONSTS[word]
    if word in LOGENTRIES_FUNCS:
        return LOGENTRIES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOGENTRIES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOGENTRIES_TOKEN.sub(_logentries_replace, text)

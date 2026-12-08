"""مولّد تلقائياً — مكتبة aethel_telemetry لـ APL.

مكتبة aethel للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aethel، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AETHEL_TELEMETRY_FUNCS = {
    "ايثيل_تراك_تراسيد": "aethel.trace.traced",
    "ايثيل_تراك_تراك_كونتيكست": "aethel.trace.TraceContext",
    "ايثيل_تراك_جينيرات_يد": "aethel.trace.generate_id",
    "ايثيل_تراك_كورينت_تراك_يد": "aethel.trace.current_trace_id",
    "ايثيل_تراك_كورينت_سبان_يد": "aethel.trace.current_span_id",
    "ايثيل_تسجيل_ستروكتوريد_لوجير": "aethel.logging.StructuredLogger",
    "ايثيل_تسجيل_ستروكتوريد_لوجير_خطأ": "aethel.logging.StructuredLogger.error",
    "ايثيل_تسجيل_ستروكتوريد_لوجير_ديبوج": "aethel.logging.StructuredLogger.debug",
    "ايثيل_تسجيل_ستروكتوريد_لوجير_معلومات": "aethel.logging.StructuredLogger.info",
    "ايثيل_تسجيل_ستروكتوريد_لوجير_وارن": "aethel.logging.StructuredLogger.warn",
    "ايثيل_تسجيل_سجل_ليفيل": "aethel.logging.LogLevel",
    "ايثيل_كلي_مين": "aethel.cli.main",
    "ايثيل_ميتريكس_جاوج": "aethel.metrics.Gauge",
    "ايثيل_ميتريكس_جاوج_ضبط": "aethel.metrics.Gauge.set",
    "ايثيل_ميتريكس_كاونتير": "aethel.metrics.Counter",
    "ايثيل_ميتريكس_كاونتير_ينك": "aethel.metrics.Counter.inc",
    "ايثيل_ميتريكس_ميتريكس_ريجيستري": "aethel.metrics.MetricsRegistry",
    "ايثيل_ميتريكس_ميتريكس_ريجيستري_جاوج": "aethel.metrics.MetricsRegistry.gauge",
    "ايثيل_ميتريكس_ميتريكس_ريجيستري_سنابشوت": "aethel.metrics.MetricsRegistry.snapshot",
    "ايثيل_ميتريكس_ميتريكس_ريجيستري_كاونتير": "aethel.metrics.MetricsRegistry.counter",
}

AETHEL_TELEMETRY_CONSTS = {
    "ايثيل_تسجيل_سجل_ليفيل_DEBUG": "aethel.logging.LogLevel.DEBUG",
    "ايثيل_تسجيل_سجل_ليفيل_ERROR": "aethel.logging.LogLevel.ERROR",
    "ايثيل_تسجيل_سجل_ليفيل_INFO": "aethel.logging.LogLevel.INFO",
    "ايثيل_تسجيل_سجل_ليفيل_WARN": "aethel.logging.LogLevel.WARN",
}

IMPORT_MODULES = ['aethel', 'aethel.cli', 'aethel.logging', 'aethel.metrics', 'aethel.trace']
IMPORT_CHECK = r"(?<![\w.])(?:aethel)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AETHEL_TELEMETRY_HELP = [
    "# aethel_telemetry - مكتبة aethel للغة APL",
]

_AETHEL_TELEMETRY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aethel_telemetry_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AETHEL_TELEMETRY_CONSTS:
        return AETHEL_TELEMETRY_CONSTS[word]
    if word in AETHEL_TELEMETRY_FUNCS:
        return AETHEL_TELEMETRY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AETHEL_TELEMETRY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AETHEL_TELEMETRY_TOKEN.sub(_aethel_telemetry_replace, text)

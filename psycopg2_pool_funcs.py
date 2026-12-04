"""مولّد تلقائياً — مكتبة psycopg2_pool لـ APL.

مكتبة psycopg2_pool للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية psycopg2_pool، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PSYCOPG2_POOL_FUNCS = {
    "بسيكوبج_2_بول_بول_خطأ": "psycopg2_pool.PoolError",
    "بسيكوبج_2_بول_ثريد_ساف_كونيكتيون_بول": "psycopg2_pool.ThreadSafeConnectionPool",
    "بسيكوبج_2_بول_ثريد_ساف_كونيكتيون_بول_امسح": "psycopg2_pool.ThreadSafeConnectionPool.clear",
    "بسيكوبج_2_بول_ثريد_ساف_كونيكتيون_بول_بوتكون": "psycopg2_pool.ThreadSafeConnectionPool.putconn",
    "بسيكوبج_2_بول_ثريد_ساف_كونيكتيون_بول_جيتكون": "psycopg2_pool.ThreadSafeConnectionPool.getconn",
    "بسيكوبج_2_بول_كونيكتيون_بول": "psycopg2_pool.ConnectionPool",
    "بسيكوبج_2_بول_كونيكتيون_بول_امسح": "psycopg2_pool.ConnectionPool.clear",
    "بسيكوبج_2_بول_كونيكتيون_بول_بوتكون": "psycopg2_pool.ConnectionPool.putconn",
    "بسيكوبج_2_بول_كونيكتيون_بول_جيتكون": "psycopg2_pool.ConnectionPool.getconn",
}

PSYCOPG2_POOL_CONSTS = {
}

IMPORT_MODULES = ['psycopg2_pool']
IMPORT_CHECK = r"(?<![\w.])(?:psycopg2_pool)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PSYCOPG2_POOL_HELP = [
    "# psycopg2_pool - مكتبة psycopg2_pool للغة APL",
]

_PSYCOPG2_POOL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _psycopg2_pool_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PSYCOPG2_POOL_CONSTS:
        return PSYCOPG2_POOL_CONSTS[word]
    if word in PSYCOPG2_POOL_FUNCS:
        return PSYCOPG2_POOL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PSYCOPG2_POOL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PSYCOPG2_POOL_TOKEN.sub(_psycopg2_pool_replace, text)

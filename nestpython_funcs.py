"""مولّد تلقائياً — مكتبة nestpython لـ APL.

مكتبة nestpython للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nestpython، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

NESTPYTHON_FUNCS = {
    "نيستبيثون_فيليس_نبويلد": "nestpython.files.nbuild",
    "نيستبيثون_فيليس_نكومبيل": "nestpython.files.ncompile",
    "نيستبيثون_فيليس_نكومبيل_إلى": "nestpython.files.ncompile_to",
    "نيستبيثون_فيليس_نيكسيك": "nestpython.files.nexec",
    "نيستبيثون_مين_نكومبيل": "nestpython.main.ncompile",
    "نيستبيثون_مين_نيكسيك": "nestpython.main.nexec",
    "نيستبيثون_يمبورتس_مي_فيندير": "nestpython.imports.MyFinder",
    "نيستبيثون_يمبورتس_مي_فيندير_جد_سبيك": "nestpython.imports.MyFinder.find_spec",
    "نيستبيثون_يمبورتس_نبكس_لودير": "nestpython.imports.NpxLoader",
    "نيستبيثون_يمبورتس_نبكس_لودير_جلب_بيانات": "nestpython.imports.NpxLoader.get_data",
    "نيستبيثون_يمبورتس_نبكس_لودير_جلب_فيلينام": "nestpython.imports.NpxLoader.get_filename",
    "نيستبيثون_يمبورتس_نبكس_لودير_ساورك_إلى_كود": "nestpython.imports.NpxLoader.source_to_code",
    "نيستبيثون_يمبورتس_نبي_لودير": "nestpython.imports.NpyLoader",
    "نيستبيثون_يمبورتس_نبي_لودير_جلب_بيانات": "nestpython.imports.NpyLoader.get_data",
    "نيستبيثون_يمبورتس_نبي_لودير_جلب_فيلينام": "nestpython.imports.NpyLoader.get_filename",
    "نيستبيثون_يمبورتس_نبي_لودير_ساورك_إلى_كود": "nestpython.imports.NpyLoader.source_to_code",
}

NESTPYTHON_CONSTS = {
}

IMPORT_MODULES = ['nestpython', 'nestpython.files', 'nestpython.imports', 'nestpython.main']
IMPORT_CHECK = r"(?<![\w.])(?:nestpython)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

NESTPYTHON_HELP = [
    "# nestpython - مكتبة nestpython للغة APL",
]

_NESTPYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _nestpython_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in NESTPYTHON_CONSTS:
        return NESTPYTHON_CONSTS[word]
    if word in NESTPYTHON_FUNCS:
        return NESTPYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def NESTPYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _NESTPYTHON_TOKEN.sub(_nestpython_replace, text)

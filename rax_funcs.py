"""مولّد تلقائياً — مكتبة rax لـ APL.

مكتبة docs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية docs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RAX_FUNCS = {
    "دوكس_جيندوكس_بارس_ارجس": "docs.gendocs.parse_args",
    "دوكس_جيندوكس_باليت_اسم_رتّب_مفتاح": "docs.gendocs.palette_name_sort_key",
    "دوكس_جيندوكس_جد_باليتيس": "docs.gendocs.find_palettes",
    "دوكس_جيندوكس_جين_يماجيس": "docs.gendocs.gen_images",
    "دوكس_جيندوكس_ريندير_دوك_باج": "docs.gendocs.render_doc_page",
    "دوكس_جيندوكس_مكدوكس": "docs.gendocs.mkdocs",
    "دوكس_جيندوكس_مين": "docs.gendocs.main",
}

RAX_CONSTS = {
}

IMPORT_MODULES = ['docs', 'docs.gendocs']
IMPORT_CHECK = r"(?<![\w.])(?:docs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RAX_HELP = [
    "# rax - مكتبة docs للغة APL",
]

_RAX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rax_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RAX_CONSTS:
        return RAX_CONSTS[word]
    if word in RAX_FUNCS:
        return RAX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RAX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RAX_TOKEN.sub(_rax_replace, text)

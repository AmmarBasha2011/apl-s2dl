"""مولّد تلقائياً — مكتبة s2dl لـ APL.

مكتبة s2dl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية s2dl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

S2DL_FUNCS = {
    "س_2_دل_س_2_دل_بويلد_دونلود_ورل": "s2dl.s2dl.build_download_url",
    "س_2_دل_س_2_دل_جلب_أساس_ورل": "s2dl.s2dl.get_base_url",
    "س_2_دل_س_2_دل_جلب_بروسيسينج_ليفيل": "s2dl.s2dl.get_processing_level",
    "س_2_دل_س_2_دل_جلب_كسمل": "s2dl.s2dl.get_xml",
    "س_2_دل_س_2_دل_ساف_ملف_فروم_ورل": "s2dl.s2dl.save_file_from_url",
    "س_2_دل_س_2_دل_فاليدات_ضرب_يد": "s2dl.s2dl.validate_product_id",
    "س_2_دل_س_2_دل_فيتش_بيانات_فروم_ورل": "s2dl.s2dl.fetch_data_from_url",
    "س_2_دل_س_2_دل_فيتش_سينجل_سينتينيل_ضرب": "s2dl.s2dl.fetch_single_sentinel_product",
    "س_2_دل_س_2_دل_فيتش_ضرب_بيانات": "s2dl.s2dl.fetch_product_data",
    "س_2_دل_س_2_دل_فيتش_مولتيبل_سينتينيل_برودوكتس": "s2dl.s2dl.fetch_multiple_sentinel_products",
    "س_2_دل_س_2_دل_يكستراكت_ديتيلس_فروم_ضرب_يد": "s2dl.s2dl.extract_details_from_product_id",
}

S2DL_CONSTS = {
}

IMPORT_MODULES = ['s2dl', 's2dl.s2dl']
IMPORT_CHECK = r"(?<![\w.])(?:s2dl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

S2DL_HELP = [
    "# s2dl - مكتبة s2dl للغة APL",
]

_S2DL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _s2dl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in S2DL_CONSTS:
        return S2DL_CONSTS[word]
    if word in S2DL_FUNCS:
        return S2DL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def S2DL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _S2DL_TOKEN.sub(_s2dl_replace, text)

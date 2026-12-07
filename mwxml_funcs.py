"""مولّد تلقائياً — مكتبة mwxml لـ APL.

مكتبة mwxml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mwxml، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MWXML_FUNCS = {
    "موكسمل_يتيراتيون_باج_باج": "mwxml.iteration.page.Page",
    "موكسمل_يتيراتيون_باج_باج_حمّل_ريفيسيونس": "mwxml.iteration.page.Page.load_revisions",
    "موكسمل_يتيراتيون_باج_باج_فروم_يليمينت": "mwxml.iteration.page.Page.from_element",
    "موكسمل_يتيراتيون_باج_باج_ينيتياليز": "mwxml.iteration.page.Page.initialize",
    "موكسمل_يتيراتيون_باج_نورماليز_تيتل": "mwxml.iteration.page.normalize_title",
    "موكسمل_يتيراتيون_باج_يكستراكت_ناميسباك": "mwxml.iteration.page.extract_namespace",
    "موكسمل_يتيراتيون_ريفيسيون_ريفيسيون": "mwxml.iteration.revision.Revision",
    "موكسمل_يتيراتيون_ريفيسيون_ريفيسيون_فروم_يليمينت": "mwxml.iteration.revision.Revision.from_element",
    "موكسمل_يتيراتيون_سجل_عنصر_سجل_عنصر": "mwxml.iteration.log_item.LogItem",
    "موكسمل_يتيراتيون_سجل_عنصر_سجل_عنصر_فروم_يليمينت": "mwxml.iteration.log_item.LogItem.from_element",
    "موكسمل_يتيراتيون_سلوتس_سلوتس": "mwxml.iteration.slots.Slots",
    "موكسمل_يتيراتيون_سلوتس_كونتينت": "mwxml.iteration.slots.Content",
    "موكسمل_يتيراتيون_سلوتس_كونتينت_فروم_يليمينت": "mwxml.iteration.slots.Content.from_element",
    "موكسمل_يتيراتيون_سيت_معلومات_سيت_معلومات": "mwxml.iteration.site_info.SiteInfo",
    "موكسمل_يتيراتيون_سيت_معلومات_سيت_معلومات_حمّل_ناميسباسيس": "mwxml.iteration.site_info.SiteInfo.load_namespaces",
    "موكسمل_يتيراتيون_سيت_معلومات_سيت_معلومات_فروم_يليمينت": "mwxml.iteration.site_info.SiteInfo.from_element",
    "موكسمل_يتيراتيون_سيت_معلومات_سيت_معلومات_ينيتياليز": "mwxml.iteration.site_info.SiteInfo.initialize",
    "موكسمل_يتيراتيون_فرّغ_فرّغ": "mwxml.iteration.dump.Dump",
    "موكسمل_يتيراتيون_فرّغ_فرّغ_بروسيس_عنصر": "mwxml.iteration.dump.Dump.process_item",
    "موكسمل_يتيراتيون_فرّغ_فرّغ_حمّل_عناصر": "mwxml.iteration.dump.Dump.load_items",
    "موكسمل_يتيراتيون_فرّغ_فرّغ_فروم_باج_كسمل": "mwxml.iteration.dump.Dump.from_page_xml",
    "موكسمل_يتيراتيون_فرّغ_فرّغ_فروم_ملف": "mwxml.iteration.dump.Dump.from_file",
    "موكسمل_يتيراتيون_فرّغ_فرّغ_فروم_يليمينت": "mwxml.iteration.dump.Dump.from_element",
    "موكسمل_يتيراتيون_ناميسباك_ناميسباك": "mwxml.iteration.namespace.Namespace",
    "موكسمل_يتيراتيون_ناميسباك_ناميسباك_فروم_يليمينت": "mwxml.iteration.namespace.Namespace.from_element",
    "موكسمل_يتيراتيون_وتيل_استهلك_تاجس": "mwxml.iteration.util.consume_tags",
    "موكسمل_يتيراتيون_وسير_وسير": "mwxml.iteration.user.User",
    "موكسمل_يتيراتيون_وسير_وسير_فروم_يليمينت": "mwxml.iteration.user.User.from_element",
    "موكسمل_يرورس_مالفورميد_XML": "mwxml.errors.MalformedXML",
    "موكسمل_يليمينت_مكرر_تريم_نس": "mwxml.element_iterator.trim_ns",
    "موكسمل_يليمينت_مكرر_يفينت_بوينتير": "mwxml.element_iterator.EventPointer",
    "موكسمل_يليمينت_مكرر_يفينت_بوينتير_ديبث": "mwxml.element_iterator.EventPointer.depth",
    "موكسمل_يليمينت_مكرر_يفينت_بوينتير_فروم_ملف": "mwxml.element_iterator.EventPointer.from_file",
    "موكسمل_يليمينت_مكرر_يليمينت_مكرر": "mwxml.element_iterator.ElementIterator",
    "موكسمل_يليمينت_مكرر_يليمينت_مكرر_اتر": "mwxml.element_iterator.ElementIterator.attr",
    "موكسمل_يليمينت_مكرر_يليمينت_مكرر_امسح": "mwxml.element_iterator.ElementIterator.clear",
    "موكسمل_يليمينت_مكرر_يليمينت_مكرر_فروم_ملف": "mwxml.element_iterator.ElementIterator.from_file",
    "موكسمل_يليمينت_مكرر_يليمينت_مكرر_فروم_نص": "mwxml.element_iterator.ElementIterator.from_string",
    "موكسمل_يليمينت_مكرر_يليمينت_مكرر_كومبليت": "mwxml.element_iterator.ElementIterator.complete",
}

MWXML_CONSTS = {
}

IMPORT_MODULES = ['mwxml', 'mwxml.element_iterator', 'mwxml.errors', 'mwxml.iteration.dump', 'mwxml.iteration.log_item', 'mwxml.iteration.namespace', 'mwxml.iteration.page', 'mwxml.iteration.revision', 'mwxml.iteration.site_info', 'mwxml.iteration.slots', 'mwxml.iteration.user', 'mwxml.iteration.util', 'mwxml.map.map', 'mwxml.utilities.dump2revdocs', 'mwxml.utilities.inflate', 'mwxml.utilities.normalize', 'mwxml.utilities.validate']
IMPORT_CHECK = r"(?<![\w.])(?:mwxml)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MWXML_HELP = [
    "# mwxml - مكتبة mwxml للغة APL",
]

_MWXML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mwxml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MWXML_CONSTS:
        return MWXML_CONSTS[word]
    if word in MWXML_FUNCS:
        return MWXML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MWXML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MWXML_TOKEN.sub(_mwxml_replace, text)

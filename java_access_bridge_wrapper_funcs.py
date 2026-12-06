"""مولّد تلقائياً — مكتبة java_access_bridge_wrapper لـ APL.

مكتبة JABWrapper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية JABWrapper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JAVA_ACCESS_BRIDGE_WRAPPER_FUNCS = {
    "JAB_غلاف_جاب_أنواع_اكسيس_بريدج_فيرسيون_معلومات": "JABWrapper.jab_types.AccessBridgeVersionInfo",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_اكتيون_معلومات": "JABWrapper.jab_types.AccessibleActionInfo",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_اكتيونس": "JABWrapper.jab_types.AccessibleActions",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_اكتيونس_إلى_دو": "JABWrapper.jab_types.AccessibleActionsToDo",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_تابل_سيل_معلومات": "JABWrapper.jab_types.AccessibleTableCellInfo",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_تابل_معلومات": "JABWrapper.jab_types.AccessibleTableInfo",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_ريلاتيون_ضبط_معلومات": "JABWrapper.jab_types.AccessibleRelationSetInfo",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_ريلاتيون_معلومات": "JABWrapper.jab_types.AccessibleRelationInfo",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_كونتيكست_معلومات": "JABWrapper.jab_types.AccessibleContextInfo",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_مفتاح_بيندينج_معلومات": "JABWrapper.jab_types.AccessibleKeyBindingInfo",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_مفتاح_بيندينجس": "JABWrapper.jab_types.AccessibleKeyBindings",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_نص_اتريبوتيس_معلومات": "JABWrapper.jab_types.AccessibleTextAttributesInfo",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_نص_ريكت_معلومات": "JABWrapper.jab_types.AccessibleTextRectInfo",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_نص_سيليكتيون_معلومات": "JABWrapper.jab_types.AccessibleTextSelectionInfo",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_نص_عناصر_معلومات": "JABWrapper.jab_types.AccessibleTextItemsInfo",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_نص_معلومات": "JABWrapper.jab_types.AccessibleTextInfo",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_هيبيرتيكست_معلومات": "JABWrapper.jab_types.AccessibleHypertextInfo",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_هيبيرلينك_معلومات": "JABWrapper.jab_types.AccessibleHyperlinkInfo",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_يكون_معلومات": "JABWrapper.jab_types.AccessibleIconInfo",
    "JAB_غلاف_جاب_أنواع_اكسيسيبل_يكونس": "JABWrapper.jab_types.AccessibleIcons",
    "JAB_غلاف_جاب_أنواع_جافا_وبجيكت": "JABWrapper.jab_types.JavaObject",
    "JAB_غلاف_جاب_أنواع_فيسيبل_تشيلدرين_معلومات": "JABWrapper.jab_types.VisibleChildrenInfo",
    "JAB_غلاف_وتيلس_إعادة_محاولة_رد_نداء": "JABWrapper.utils.retry_callback",
    "JAB_غلاف_وتيلس_ريليس_يفينت": "JABWrapper.utils.ReleaseEvent",
    "JAB_غلاف_وتيلس_سجل_يكسيك_وقت": "JABWrapper.utils.log_exec_time",
    "JAB_غلاف_وتيلس_سيرتش_يليمينت": "JABWrapper.utils.SearchElement",
}

JAVA_ACCESS_BRIDGE_WRAPPER_CONSTS = {
    "JAB_غلاف_جاب_أنواع_MAX_ICON_INFO": "JABWrapper.jab_types.MAX_ICON_INFO",
    "JAB_غلاف_جاب_أنواع_MAX_KEY_بيندينجس": "JABWrapper.jab_types.MAX_KEY_BINDINGS",
    "JAB_غلاف_جاب_أنواع_MAX_TABLE_سيليكتيونس": "JABWrapper.jab_types.MAX_TABLE_SELECTIONS",
    "JAB_غلاف_جاب_أنواع_MAX_اكتيون_INFO": "JABWrapper.jab_types.MAX_ACTION_INFO",
    "JAB_غلاف_جاب_أنواع_MAX_اكتيونس_TO_DO": "JABWrapper.jab_types.MAX_ACTIONS_TO_DO",
    "JAB_غلاف_جاب_أنواع_MAX_ريلاتيون_تارجيتس": "JABWrapper.jab_types.MAX_RELATION_TARGETS",
    "JAB_غلاف_جاب_أنواع_MAX_ريلاتيونس": "JABWrapper.jab_types.MAX_RELATIONS",
    "JAB_غلاف_جاب_أنواع_MAX_فيسيبل_تشيلدرين_COUNT": "JABWrapper.jab_types.MAX_VISIBLE_CHILDREN_COUNT",
    "JAB_غلاف_جاب_أنواع_MAX_نص_SIZE": "JABWrapper.jab_types.MAX_STRING_SIZE",
    "JAB_غلاف_جاب_أنواع_MAX_هيبيرلينكس": "JABWrapper.jab_types.MAX_HYPERLINKS",
    "JAB_غلاف_جاب_أنواع_SHORT_نص_SIZE": "JABWrapper.jab_types.SHORT_STRING_SIZE",
    "JAB_غلاف_وتيلس_رد_نداء_ريتريس": "JABWrapper.utils.CALLBACK_RETRIES",
}

IMPORT_MODULES = ['JABWrapper', 'JABWrapper.jab_types', 'JABWrapper.utils']
IMPORT_CHECK = r"(?<![\w.])(?:JABWrapper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JAVA_ACCESS_BRIDGE_WRAPPER_HELP = [
    "# java_access_bridge_wrapper - مكتبة JABWrapper للغة APL",
]

_JAVA_ACCESS_BRIDGE_WRAPPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _java_access_bridge_wrapper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JAVA_ACCESS_BRIDGE_WRAPPER_CONSTS:
        return JAVA_ACCESS_BRIDGE_WRAPPER_CONSTS[word]
    if word in JAVA_ACCESS_BRIDGE_WRAPPER_FUNCS:
        return JAVA_ACCESS_BRIDGE_WRAPPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JAVA_ACCESS_BRIDGE_WRAPPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JAVA_ACCESS_BRIDGE_WRAPPER_TOKEN.sub(_java_access_bridge_wrapper_replace, text)

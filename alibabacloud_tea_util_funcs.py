"""مولّد تلقائياً — مكتبة alibabacloud_tea_util لـ APL.

مكتبة alibabacloud_tea_util للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية alibabacloud_tea_util، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ALIBABACLOUD_TEA_UTIL_FUNCS = {
    "اليباباكلاود_تي_وتيل_كلينت_كلينت": "alibabacloud_tea_util.client.Client",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_إلى_اري": "alibabacloud_tea_util.client.Client.to_array",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_إلى_بايتات": "alibabacloud_tea_util.client.Client.to_bytes",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_إلى_جسونسترينج": "alibabacloud_tea_util.client.Client.to_jsonstring",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_إلى_طبّق": "alibabacloud_tea_util.client.Client.to_map",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_إلى_فورم_نص": "alibabacloud_tea_util.client.Client.to_form_string",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_إلى_نص": "alibabacloud_tea_util.client.Client.to_string",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_اسيرت_اس_اري": "alibabacloud_tea_util.client.Client.assert_as_array",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_اسيرت_اس_بايتات": "alibabacloud_tea_util.client.Client.assert_as_bytes",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_اسيرت_اس_بولين": "alibabacloud_tea_util.client.Client.assert_as_boolean",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_اسيرت_اس_رقم": "alibabacloud_tea_util.client.Client.assert_as_number",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_اسيرت_اس_ريدابل": "alibabacloud_tea_util.client.Client.assert_as_readable",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_اسيرت_اس_طبّق": "alibabacloud_tea_util.client.Client.assert_as_map",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_اسيرت_اس_نص": "alibabacloud_tea_util.client.Client.assert_as_string",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_اسيرت_اس_ينتيجير": "alibabacloud_tea_util.client.Client.assert_as_integer",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_افتراضي_رقم": "alibabacloud_tea_util.client.Client.default_number",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_افتراضي_نص": "alibabacloud_tea_util.client.Client.default_string",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_اقرأ_اس_بايتات": "alibabacloud_tea_util.client.Client.read_as_bytes",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_اقرأ_اس_بايتات_اسينك": "alibabacloud_tea_util.client.Client.read_as_bytes_async",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_اقرأ_اس_جسون": "alibabacloud_tea_util.client.Client.read_as_json",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_اقرأ_اس_جسون_اسينك": "alibabacloud_tea_util.client.Client.read_as_json_async",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_اقرأ_اس_نص": "alibabacloud_tea_util.client.Client.read_as_string",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_اقرأ_اس_نص_اسينك": "alibabacloud_tea_util.client.Client.read_as_string_async",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_انيفي_طبّق_قيمة": "alibabacloud_tea_util.client.Client.anyify_map_value",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_بارس_جسون": "alibabacloud_tea_util.client.Client.parse_json",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_جلب_تاريخ_وتكسترينج": "alibabacloud_tea_util.client.Client.get_date_utcstring",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_جلب_نونك": "alibabacloud_tea_util.client.Client.get_nonce",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_جلب_هوست_اسم": "alibabacloud_tea_util.client.Client.get_host_name",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_جلب_وسير_اجينت": "alibabacloud_tea_util.client.Client.get_user_agent",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_سترينجيفي_طبّق_قيمة": "alibabacloud_tea_util.client.Client.stringify_map_value",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_فاليدات_موديل": "alibabacloud_tea_util.client.Client.validate_model",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_نوم": "alibabacloud_tea_util.client.Client.sleep",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_نوم_اسينك": "alibabacloud_tea_util.client.Client.sleep_async",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_هل_2_كسكس": "alibabacloud_tea_util.client.Client.is_2xx",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_هل_3_كسكس": "alibabacloud_tea_util.client.Client.is_3xx",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_هل_4_كسكس": "alibabacloud_tea_util.client.Client.is_4xx",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_هل_5_كسكس": "alibabacloud_tea_util.client.Client.is_5xx",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_هل_ونسيت": "alibabacloud_tea_util.client.Client.is_unset",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_يكوال_رقم": "alibabacloud_tea_util.client.Client.equal_number",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_يكوال_نص": "alibabacloud_tea_util.client.Client.equal_string",
    "اليباباكلاود_تي_وتيل_كلينت_كلينت_يمبتي": "alibabacloud_tea_util.client.Client.empty",
    "اليباباكلاود_تي_وتيل_موديلس_رونتيم_خيارات": "alibabacloud_tea_util.models.RuntimeOptions",
    "اليباباكلاود_تي_وتيل_موديلس_رونتيم_خيارات_إلى_طبّق": "alibabacloud_tea_util.models.RuntimeOptions.to_map",
    "اليباباكلاود_تي_وتيل_موديلس_رونتيم_خيارات_فاليدات": "alibabacloud_tea_util.models.RuntimeOptions.validate",
    "اليباباكلاود_تي_وتيل_موديلس_رونتيم_خيارات_فروم_طبّق": "alibabacloud_tea_util.models.RuntimeOptions.from_map",
    "اليباباكلاود_تي_وتيل_موديلس_يكستيندس_باراميتيرس": "alibabacloud_tea_util.models.ExtendsParameters",
    "اليباباكلاود_تي_وتيل_موديلس_يكستيندس_باراميتيرس_إلى_طبّق": "alibabacloud_tea_util.models.ExtendsParameters.to_map",
    "اليباباكلاود_تي_وتيل_موديلس_يكستيندس_باراميتيرس_فاليدات": "alibabacloud_tea_util.models.ExtendsParameters.validate",
    "اليباباكلاود_تي_وتيل_موديلس_يكستيندس_باراميتيرس_فروم_طبّق": "alibabacloud_tea_util.models.ExtendsParameters.from_map",
}

ALIBABACLOUD_TEA_UTIL_CONSTS = {
}

IMPORT_MODULES = ['alibabacloud_tea_util', 'alibabacloud_tea_util.client', 'alibabacloud_tea_util.models']
IMPORT_CHECK = r"(?<![\w.])(?:alibabacloud_tea_util)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ALIBABACLOUD_TEA_UTIL_HELP = [
    "# alibabacloud_tea_util - مكتبة alibabacloud_tea_util للغة APL",
]

_ALIBABACLOUD_TEA_UTIL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _alibabacloud_tea_util_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ALIBABACLOUD_TEA_UTIL_CONSTS:
        return ALIBABACLOUD_TEA_UTIL_CONSTS[word]
    if word in ALIBABACLOUD_TEA_UTIL_FUNCS:
        return ALIBABACLOUD_TEA_UTIL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ALIBABACLOUD_TEA_UTIL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ALIBABACLOUD_TEA_UTIL_TOKEN.sub(_alibabacloud_tea_util_replace, text)

"""مولّد تلقائياً — مكتبة axiom_py لـ APL.

مكتبة axiom_py للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية axiom_py، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AXIOM_PY_FUNCS = {
    "اكسيوم_بي_انوتاتيونس_اسينك_اسينك_انوتاتيونس_كلينت": "axiom_py.annotations_async.AsyncAnnotationsClient",
    "اكسيوم_بي_انوتاتيونس_اسينك_اسينك_انوتاتيونس_كلينت_إنشاء": "axiom_py.annotations_async.AsyncAnnotationsClient.create",
    "اكسيوم_بي_انوتاتيونس_اسينك_اسينك_انوتاتيونس_كلينت_احذف": "axiom_py.annotations_async.AsyncAnnotationsClient.delete",
    "اكسيوم_بي_انوتاتيونس_اسينك_اسينك_انوتاتيونس_كلينت_جلب": "axiom_py.annotations_async.AsyncAnnotationsClient.get",
    "اكسيوم_بي_انوتاتيونس_اسينك_اسينك_انوتاتيونس_كلينت_حدّث": "axiom_py.annotations_async.AsyncAnnotationsClient.update",
    "اكسيوم_بي_انوتاتيونس_اسينك_اسينك_انوتاتيونس_كلينت_قائمة": "axiom_py.annotations_async.AsyncAnnotationsClient.list",
    "اكسيوم_بي_انوتاتيونس_انوتاتيون": "axiom_py.annotations.Annotation",
    "اكسيوم_بي_انوتاتيونس_انوتاتيون_إنشاء_ريكويست": "axiom_py.annotations.AnnotationCreateRequest",
    "اكسيوم_بي_انوتاتيونس_انوتاتيون_حدّث_ريكويست": "axiom_py.annotations.AnnotationUpdateRequest",
    "اكسيوم_بي_انوتاتيونس_انوتاتيونس_كلينت": "axiom_py.annotations.AnnotationsClient",
    "اكسيوم_بي_انوتاتيونس_انوتاتيونس_كلينت_إنشاء": "axiom_py.annotations.AnnotationsClient.create",
    "اكسيوم_بي_انوتاتيونس_انوتاتيونس_كلينت_احذف": "axiom_py.annotations.AnnotationsClient.delete",
    "اكسيوم_بي_انوتاتيونس_انوتاتيونس_كلينت_جلب": "axiom_py.annotations.AnnotationsClient.get",
    "اكسيوم_بي_انوتاتيونس_انوتاتيونس_كلينت_حدّث": "axiom_py.annotations.AnnotationsClient.update",
    "اكسيوم_بي_انوتاتيونس_انوتاتيونس_كلينت_قائمة": "axiom_py.annotations.AnnotationsClient.list",
    "اكسيوم_بي_تسجيل_اسينك_اسينك_اكسيوم_هاندلير": "axiom_py.logging_async.AsyncAxiomHandler",
    "اكسيوم_بي_تسجيل_اسينك_اسينك_اكسيوم_هاندلير_أغلق": "axiom_py.logging_async.AsyncAxiomHandler.close",
    "اكسيوم_بي_تسجيل_اسينك_اسينك_اكسيوم_هاندلير_فلوش": "axiom_py.logging_async.AsyncAxiomHandler.flush",
    "اكسيوم_بي_تسجيل_اسينك_اسينك_اكسيوم_هاندلير_يميت": "axiom_py.logging_async.AsyncAxiomHandler.emit",
    "اكسيوم_بي_تسجيل_اكسيوم_هاندلير": "axiom_py.logging.AxiomHandler",
    "اكسيوم_بي_تسجيل_اكسيوم_هاندلير_فلوش": "axiom_py.logging.AxiomHandler.flush",
    "اكسيوم_بي_تسجيل_اكسيوم_هاندلير_يميت": "axiom_py.logging.AxiomHandler.emit",
    "اكسيوم_بي_توكينس_إنشاء_توكين_ريسبونس": "axiom_py.tokens.CreateTokenResponse",
    "اكسيوم_بي_توكينس_إنشاء_توكين_ريكويست": "axiom_py.tokens.CreateTokenRequest",
    "اكسيوم_بي_توكينس_ابي_توكين": "axiom_py.tokens.ApiToken",
    "اكسيوم_بي_توكينس_اسينك_اسينك_توكينس_كلينت": "axiom_py.tokens_async.AsyncTokensClient",
    "اكسيوم_بي_توكينس_اسينك_اسينك_توكينس_كلينت_إنشاء": "axiom_py.tokens_async.AsyncTokensClient.create",
    "اكسيوم_بي_توكينس_اسينك_اسينك_توكينس_كلينت_احذف": "axiom_py.tokens_async.AsyncTokensClient.delete",
    "اكسيوم_بي_توكينس_اسينك_اسينك_توكينس_كلينت_جلب": "axiom_py.tokens_async.AsyncTokensClient.get",
    "اكسيوم_بي_توكينس_اسينك_اسينك_توكينس_كلينت_ريجينيرات": "axiom_py.tokens_async.AsyncTokensClient.regenerate",
    "اكسيوم_بي_توكينس_اسينك_اسينك_توكينس_كلينت_قائمة": "axiom_py.tokens_async.AsyncTokensClient.list",
    "اكسيوم_بي_توكينس_توكين_داتاسيت_كابابيليتيس": "axiom_py.tokens.TokenDatasetCapabilities",
    "اكسيوم_بي_توكينس_توكين_ورجانيزاتيون_كابابيليتيس": "axiom_py.tokens.TokenOrganizationCapabilities",
    "اكسيوم_بي_توكينس_توكينس_كلينت": "axiom_py.tokens.TokensClient",
    "اكسيوم_بي_توكينس_توكينس_كلينت_إنشاء": "axiom_py.tokens.TokensClient.create",
    "اكسيوم_بي_توكينس_توكينس_كلينت_احذف": "axiom_py.tokens.TokensClient.delete",
    "اكسيوم_بي_توكينس_توكينس_كلينت_جلب": "axiom_py.tokens.TokensClient.get",
    "اكسيوم_بي_توكينس_توكينس_كلينت_ريجينيرات": "axiom_py.tokens.TokensClient.regenerate",
    "اكسيوم_بي_توكينس_توكينس_كلينت_قائمة": "axiom_py.tokens.TokensClient.list",
    "اكسيوم_بي_توكينس_ريجينيرات_توكين_ريكويست": "axiom_py.tokens.RegenerateTokenRequest",
    "اكسيوم_بي_داتاسيتس_اسينك_اسينك_داتاسيتس_كلينت": "axiom_py.datasets_async.AsyncDatasetsClient",
    "اكسيوم_بي_داتاسيتس_اسينك_اسينك_داتاسيتس_كلينت_إنشاء": "axiom_py.datasets_async.AsyncDatasetsClient.create",
    "اكسيوم_بي_داتاسيتس_اسينك_اسينك_داتاسيتس_كلينت_احذف": "axiom_py.datasets_async.AsyncDatasetsClient.delete",
    "اكسيوم_بي_داتاسيتس_اسينك_اسينك_داتاسيتس_كلينت_تريم": "axiom_py.datasets_async.AsyncDatasetsClient.trim",
    "اكسيوم_بي_داتاسيتس_اسينك_اسينك_داتاسيتس_كلينت_جلب": "axiom_py.datasets_async.AsyncDatasetsClient.get",
    "اكسيوم_بي_داتاسيتس_اسينك_اسينك_داتاسيتس_كلينت_جلب_قائمة": "axiom_py.datasets_async.AsyncDatasetsClient.get_list",
    "اكسيوم_بي_داتاسيتس_اسينك_اسينك_داتاسيتس_كلينت_حدّث": "axiom_py.datasets_async.AsyncDatasetsClient.update",
    "اكسيوم_بي_داتاسيتس_تريم_ريكويست": "axiom_py.datasets.TrimRequest",
    "اكسيوم_بي_داتاسيتس_داتاسيت": "axiom_py.datasets.Dataset",
    "اكسيوم_بي_داتاسيتس_داتاسيت_إنشاء_ريكويست": "axiom_py.datasets.DatasetCreateRequest",
    "اكسيوم_بي_داتاسيتس_داتاسيت_حدّث_ريكويست": "axiom_py.datasets.DatasetUpdateRequest",
    "اكسيوم_بي_داتاسيتس_داتاسيتس_كلينت": "axiom_py.datasets.DatasetsClient",
    "اكسيوم_بي_داتاسيتس_داتاسيتس_كلينت_إنشاء": "axiom_py.datasets.DatasetsClient.create",
    "اكسيوم_بي_داتاسيتس_داتاسيتس_كلينت_احذف": "axiom_py.datasets.DatasetsClient.delete",
    "اكسيوم_بي_داتاسيتس_داتاسيتس_كلينت_تريم": "axiom_py.datasets.DatasetsClient.trim",
    "اكسيوم_بي_داتاسيتس_داتاسيتس_كلينت_جلب": "axiom_py.datasets.DatasetsClient.get",
    "اكسيوم_بي_داتاسيتس_داتاسيتس_كلينت_جلب_قائمة": "axiom_py.datasets.DatasetsClient.get_list",
    "اكسيوم_بي_داتاسيتس_داتاسيتس_كلينت_حدّث": "axiom_py.datasets.DatasetsClient.update",
    "اكسيوم_بي_ستروكتلوج_اسينك_اسينك_اكسيوم_بروسيسور": "axiom_py.structlog_async.AsyncAxiomProcessor",
    "اكسيوم_بي_ستروكتلوج_اسينك_اسينك_اكسيوم_بروسيسور_فلوش": "axiom_py.structlog_async.AsyncAxiomProcessor.flush",
    "اكسيوم_بي_ستروكتلوج_اكسيوم_بروسيسور": "axiom_py.structlog.AxiomProcessor",
    "اكسيوم_بي_ستروكتلوج_اكسيوم_بروسيسور_فلوش": "axiom_py.structlog.AxiomProcessor.flush",
    "اكسيوم_بي_كلينت_ابل_خيارات": "axiom_py.client.AplOptions",
    "اكسيوم_بي_كلينت_اسينك_اسينك_كلينت": "axiom_py.client_async.AsyncClient",
    "اكسيوم_بي_كلينت_اسينك_اسينك_كلينت_أغلق": "axiom_py.client_async.AsyncClient.close",
    "اكسيوم_بي_كلينت_اسينك_اسينك_كلينت_ابل_كويري": "axiom_py.client_async.AsyncClient.apl_query",
    "اكسيوم_بي_كلينت_اسينك_اسينك_كلينت_كويري": "axiom_py.client_async.AsyncClient.query",
    "اكسيوم_بي_كلينت_اسينك_اسينك_كلينت_مبل_كويري": "axiom_py.client_async.AsyncClient.mpl_query",
    "اكسيوم_بي_كلينت_اسينك_اسينك_كلينت_هل_يدج_كونفيجوريد": "axiom_py.client_async.AsyncClient.is_edge_configured",
    "اكسيوم_بي_كلينت_اسينك_اسينك_كلينت_ينجيست": "axiom_py.client_async.AsyncClient.ingest",
    "اكسيوم_بي_كلينت_اسينك_اسينك_كلينت_ينجيست_يفينتس": "axiom_py.client_async.AsyncClient.ingest_events",
    "اكسيوم_بي_كلينت_اكسيوم_خطأ": "axiom_py.client.AxiomError",
    "اكسيوم_بي_كلينت_بيرسونال_توكين_نوت_سوبورتيد_فور_يدج_خطأ": "axiom_py.client.PersonalTokenNotSupportedForEdgeError",
    "اكسيوم_بي_كلينت_ريس_ريسبونس_خطأ": "axiom_py.client.raise_response_error",
    "اكسيوم_بي_كلينت_كلينت": "axiom_py.client.Client",
    "اكسيوم_بي_كلينت_كلينت_ابل_كويري": "axiom_py.client.Client.apl_query",
    "اكسيوم_بي_كلينت_كلينت_شوتدون_هوك": "axiom_py.client.Client.shutdown_hook",
    "اكسيوم_بي_كلينت_كلينت_قبل_شوتدون": "axiom_py.client.Client.before_shutdown",
    "اكسيوم_بي_كلينت_كلينت_كويري": "axiom_py.client.Client.query",
    "اكسيوم_بي_كلينت_كلينت_مبل_كويري": "axiom_py.client.Client.mpl_query",
    "اكسيوم_بي_كلينت_كلينت_هل_يدج_كونفيجوريد": "axiom_py.client.Client.is_edge_configured",
    "اكسيوم_بي_كلينت_كلينت_ينجيست": "axiom_py.client.Client.ingest",
    "اكسيوم_بي_كلينت_كلينت_ينجيست_يفينتس": "axiom_py.client.Client.ingest_events",
    "اكسيوم_بي_كلينت_كونتينت_نوع": "axiom_py.client.ContentType",
    "اكسيوم_بي_كلينت_كونتينت_ينكودينج": "axiom_py.client.ContentEncoding",
    "اكسيوم_بي_كلينت_مبل_خيارات": "axiom_py.client.MplOptions",
    "اكسيوم_بي_كلينت_يدج_ريسولوتيون_خطأ": "axiom_py.client.EdgeResolutionError",
    "اكسيوم_بي_كلينت_ينجيست_خيارات": "axiom_py.client.IngestOptions",
    "اكسيوم_بي_كلينت_ينجيست_ستاتوس": "axiom_py.client.IngestStatus",
    "اكسيوم_بي_كلينت_ينجيست_فيلور": "axiom_py.client.IngestFailure",
    "اكسيوم_بي_كويري_نتيجة_اجريجاتيون": "axiom_py.query.result.Aggregation",
    "اكسيوم_بي_كويري_نتيجة_بوكيت": "axiom_py.query.result.Bucket",
    "اكسيوم_بي_كويري_نتيجة_تابل": "axiom_py.query.result.Table",
    "اكسيوم_بي_كويري_نتيجة_تابل_يفينتس": "axiom_py.query.result.Table.events",
    "اكسيوم_بي_كويري_نتيجة_جمّع": "axiom_py.query.result.Group",
    "اكسيوم_بي_كويري_نتيجة_ساورك": "axiom_py.query.result.Source",
    "اكسيوم_بي_كويري_نتيجة_فيلد": "axiom_py.query.result.Field",
    "اكسيوم_بي_كويري_نتيجة_كولومن_مكرر": "axiom_py.query.result.ColumnIterator",
    "اكسيوم_بي_كويري_نتيجة_كويري_ستاتوس": "axiom_py.query.result.QueryStatus",
    "اكسيوم_بي_كويري_نتيجة_كويري_نتيجة": "axiom_py.query.result.QueryResult",
    "اكسيوم_بي_كويري_نتيجة_مبل_سيريس_عنصر": "axiom_py.query.result.MplSeriesItem",
    "اكسيوم_بي_كويري_نتيجة_مبل_ميتاداتا": "axiom_py.query.result.MplMetadata",
    "اكسيوم_بي_كويري_نتيجة_مبل_نتيجة": "axiom_py.query.result.MplResult",
    "اكسيوم_بي_كويري_نتيجة_مدى": "axiom_py.query.result.Range",
    "اكسيوم_بي_كويري_نتيجة_ميساج": "axiom_py.query.result.Message",
    "اكسيوم_بي_كويري_نتيجة_ميساج_بريوريتي": "axiom_py.query.result.MessagePriority",
    "اكسيوم_بي_كويري_نتيجة_وردير": "axiom_py.query.result.Order",
    "اكسيوم_بي_وتيل_فروم_قاموس": "axiom_py.util.from_dict",
    "اكسيوم_بي_وتيل_فورمات_تاريخ_ووقت_رفك_3339_وتك": "axiom_py.util.format_datetime_rfc3339_utc",
    "اكسيوم_بي_وتيل_هاندل_جسون_سيرياليزاتيون": "axiom_py.util.handle_json_serialization",
    "اكسيوم_بي_وتيل_هل_بيرسونال_توكين": "axiom_py.util.is_personal_token",
    "اكسيوم_بي_وسيرس_اسينك_اسينك_وسيرس_كلينت": "axiom_py.users_async.AsyncUsersClient",
    "اكسيوم_بي_وسيرس_اسينك_اسينك_وسيرس_كلينت_كورينت": "axiom_py.users_async.AsyncUsersClient.current",
    "اكسيوم_بي_وسيرس_رول": "axiom_py.users.Role",
    "اكسيوم_بي_وسيرس_وسير": "axiom_py.users.User",
    "اكسيوم_بي_وسيرس_وسيرس_كلينت": "axiom_py.users.UsersClient",
    "اكسيوم_بي_وسيرس_وسيرس_كلينت_كورينت": "axiom_py.users.UsersClient.current",
}

AXIOM_PY_CONSTS = {
    "اكسيوم_بي_AXIOM_URL": "axiom_py.AXIOM_URL",
    "اكسيوم_بي_تسجيل_اسينك_نوتسيت": "axiom_py.logging_async.NOTSET",
    "اكسيوم_بي_تسجيل_اسينك_وارنينج": "axiom_py.logging_async.WARNING",
    "اكسيوم_بي_تسجيل_نوتسيت": "axiom_py.logging.NOTSET",
    "اكسيوم_بي_تسجيل_وارنينج": "axiom_py.logging.WARNING",
    "اكسيوم_بي_كلينت_AXIOM_URL": "axiom_py.client.AXIOM_URL",
    "اكسيوم_بي_كلينت_اسينك_AXIOM_URL": "axiom_py.client_async.AXIOM_URL",
    "اكسيوم_بي_كلينت_اسينك_افتراضي_مهلة": "axiom_py.client_async.DEFAULT_TIMEOUT",
}

IMPORT_MODULES = ['axiom_py', 'axiom_py.annotations', 'axiom_py.annotations_async', 'axiom_py.client', 'axiom_py.client_async', 'axiom_py.datasets', 'axiom_py.datasets_async', 'axiom_py.logging', 'axiom_py.logging_async', 'axiom_py.query.result', 'axiom_py.structlog', 'axiom_py.structlog_async', 'axiom_py.tokens', 'axiom_py.tokens_async', 'axiom_py.users', 'axiom_py.users_async', 'axiom_py.util']
IMPORT_CHECK = r"(?<![\w.])(?:axiom_py)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AXIOM_PY_HELP = [
    "# axiom_py - مكتبة axiom_py للغة APL",
]

_AXIOM_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _axiom_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AXIOM_PY_CONSTS:
        return AXIOM_PY_CONSTS[word]
    if word in AXIOM_PY_FUNCS:
        return AXIOM_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AXIOM_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AXIOM_PY_TOKEN.sub(_axiom_py_replace, text)

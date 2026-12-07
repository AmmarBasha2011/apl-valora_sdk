"""مولّد تلقائياً — مكتبة valora_sdk لـ APL.

مكتبة valora_sdk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية valora_sdk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VALORA_SDK_FUNCS = {
    "فالورا_سدك_إعداد_حمّل_إعداد": "valora_sdk.config.load_config",
    "فالورا_سدك_اتريبوتيون_إنشاء_ينتيتي": "valora_sdk.attribution.create_entity",
    "فالورا_سدك_اتريبوتيون_بويلد_يكسيكوتيون_بيلود": "valora_sdk.attribution.build_execution_payload",
    "فالورا_سدك_اتريبوتيون_جات_كلينت_قيمة": "valora_sdk.attribution.gate_client_value",
    "فالورا_سدك_اتريبوتيون_ديريف_يكستيرنال_يد": "valora_sdk.attribution.derive_external_id",
    "فالورا_سدك_اتريبوتيون_سلوجيفي": "valora_sdk.attribution.slugify",
    "فالورا_سدك_اتريبوتيون_ضبط_كلينت": "valora_sdk.attribution.set_client",
    "فالورا_سدك_اتريبوتيون_نامينج": "valora_sdk.attribution.naming",
    "فالورا_سدك_اتريبوتيون_نورماليز_الياس": "valora_sdk.attribution.normalize_alias",
    "فالورا_سدك_اتريبوتيون_يكستيرنال_يد_فور": "valora_sdk.attribution.external_id_for",
    "فالورا_سدك_اوث_جلب_ورجانيزاتيون_يد": "valora_sdk.auth.get_organization_id",
    "فالورا_سدك_اوث_ينسور_اوثينتيكاتيد": "valora_sdk.auth.ensure_authenticated",
    "فالورا_سدك_ترانسبورت_باتش": "valora_sdk.transport.patch",
    "فالورا_سدك_ترانسبورت_بوست": "valora_sdk.transport.post",
    "فالورا_سدك_ترانسبورت_جلب": "valora_sdk.transport.get",
    "فالورا_سدك_ترانسبورت_هتب_ريسبونس": "valora_sdk.transport.HttpResponse",
    "فالورا_سدك_ديسباتش_فلوش": "valora_sdk.dispatch.flush",
    "فالورا_سدك_ديسباتش_ينكويوي": "valora_sdk.dispatch.enqueue",
    "فالورا_سدك_ريبورتينج_ريبورت_سوبريسيد_خطأ": "valora_sdk.reporting.report_suppressed_error",
    "فالورا_سدك_ريجيستراتيون_باكفيل_سوماري": "valora_sdk.registration.BackfillSummary",
    "فالورا_سدك_ريجيستراتيون_ريجيستير_كلينت": "valora_sdk.registration.register_client",
    "فالورا_سدك_ريجيستراتيون_ريجيستير_كلينتس": "valora_sdk.registration.register_clients",
    "فالورا_سدك_سوبريسيون_سوبريس_سدك_يرورس": "valora_sdk.suppression.suppress_sdk_errors",
    "فالورا_سدك_كونتيكست_أي_ريكوردينج": "valora_sdk.context.any_recording",
    "فالورا_سدك_كونتيكست_ريكوردينج": "valora_sdk.context.recording",
    "فالورا_سدك_كونتيكست_كارينج": "valora_sdk.context.carrying",
    "فالورا_سدك_كونتيكست_كورينت": "valora_sdk.context.current",
    "فالورا_سدك_كونتيكست_نو": "valora_sdk.context.now",
    "فالورا_سدك_كونتيكست_يكسيكوتيون": "valora_sdk.context.Execution",
    "فالورا_سدك_كونتيكست_يكسيكوتيون_ستامب": "valora_sdk.context.Execution.stamp",
    "فالورا_سدك_لم_توكينس_افتح_AI_ادابتير": "valora_sdk.llm_tokens.OpenAIAdapter",
    "فالورا_سدك_لم_توكينس_افتح_AI_ادابتير_ريكويست_فيلدس": "valora_sdk.llm_tokens.OpenAIAdapter.request_fields",
    "فالورا_سدك_لم_توكينس_افتح_AI_ادابتير_هل_تدفق": "valora_sdk.llm_tokens.OpenAIAdapter.is_stream",
    "فالورا_سدك_لم_توكينس_افتح_AI_ادابتير_وسابل": "valora_sdk.llm_tokens.OpenAIAdapter.usable",
    "فالورا_سدك_لم_توكينس_افتح_AI_ادابتير_يكستراكت": "valora_sdk.llm_tokens.OpenAIAdapter.extract",
    "فالورا_سدك_لم_توكينس_افتح_AI_يمبيدينجس_ادابتير": "valora_sdk.llm_tokens.OpenAIEmbeddingsAdapter",
    "فالورا_سدك_لم_توكينس_افتح_AI_يمبيدينجس_ادابتير_يكستراكت": "valora_sdk.llm_tokens.OpenAIEmbeddingsAdapter.extract",
    "فالورا_سدك_لم_توكينس_انثروبيك_ادابتير": "valora_sdk.llm_tokens.AnthropicAdapter",
    "فالورا_سدك_لم_توكينس_انثروبيك_ادابتير_ريكويست_فيلدس": "valora_sdk.llm_tokens.AnthropicAdapter.request_fields",
    "فالورا_سدك_لم_توكينس_انثروبيك_ادابتير_وسابل": "valora_sdk.llm_tokens.AnthropicAdapter.usable",
    "فالورا_سدك_لم_توكينس_انثروبيك_ادابتير_يكستراكت": "valora_sdk.llm_tokens.AnthropicAdapter.extract",
    "فالورا_سدك_لم_توكينس_جيميني_ادابتير": "valora_sdk.llm_tokens.GeminiAdapter",
    "فالورا_سدك_لم_توكينس_جيميني_ادابتير_ريكويست_فيلدس": "valora_sdk.llm_tokens.GeminiAdapter.request_fields",
    "فالورا_سدك_لم_توكينس_جيميني_ادابتير_وسابل": "valora_sdk.llm_tokens.GeminiAdapter.usable",
    "فالورا_سدك_لم_توكينس_جيميني_ادابتير_يكستراكت": "valora_sdk.llm_tokens.GeminiAdapter.extract",
    "فالورا_سدك_لم_توكينس_ينستال": "valora_sdk.llm_tokens.install",
    "فالورا_سدك_لم_توكينس_ينسور_ينستاليد": "valora_sdk.llm_tokens.ensure_installed",
    "فالورا_سدك_مزخرف_تراك": "valora_sdk.decorator.track",
    "فالورا_سدك_يرورس_اوثينتيكاتيون_خطأ": "valora_sdk.errors.AuthenticationError",
    "فالورا_سدك_يرورس_ترانسبورت_خطأ": "valora_sdk.errors.TransportError",
    "فالورا_سدك_يرورس_ريسولوتيون_خطأ": "valora_sdk.errors.ResolutionError",
    "فالورا_سدك_يرورس_فالورا_خطأ": "valora_sdk.errors.ValoraError",
    "فالورا_سدك_يرورس_كونفيجوراتيون_خطأ": "valora_sdk.errors.ConfigurationError",
    "فالورا_سدك_يرورس_يكسيكوتيون_خطأ": "valora_sdk.errors.ExecutionError",
    "فالورا_سدك_يرورس_ينسترومينتاتيون_جاب": "valora_sdk.errors.InstrumentationGap",
    "فالورا_سدك_يكسيكوتيونس_اتاتش_توكينس": "valora_sdk.executions.attach_tokens",
    "فالورا_سدك_يكسيكوتيونس_توكين_اتاتش": "valora_sdk.executions.TokenAttach",
    "فالورا_سدك_يكسيكوتيونس_سيند": "valora_sdk.executions.send",
}

VALORA_SDK_CONSTS = {
    "فالورا_سدك_إعداد_API_KEY_ENV": "valora_sdk.config.API_KEY_ENV",
    "فالورا_سدك_إعداد_BASE_URL_ENV": "valora_sdk.config.BASE_URL_ENV",
    "فالورا_سدك_اتريبوتيون_HASH_طول": "valora_sdk.attribution.HASH_LENGTH",
    "فالورا_سدك_اتريبوتيون_MAX_SLUG_طول": "valora_sdk.attribution.MAX_SLUG_LENGTH",
    "فالورا_سدك_اتريبوتيون_MAX_يكستيرنال_ID_طول": "valora_sdk.attribution.MAX_EXTERNAL_ID_LENGTH",
    "فالورا_سدك_اتريبوتيون_إنشاء_مهلة_ثوانٍ": "valora_sdk.attribution.CREATE_TIMEOUT_SECONDS",
    "فالورا_سدك_اتريبوتيون_ريسولوتيون_CACHE_أقصى_حجم": "valora_sdk.attribution.RESOLUTION_CACHE_MAXSIZE",
    "فالورا_سدك_اتريبوتيون_كلينتس_PATH": "valora_sdk.attribution.CLIENTS_PATH",
    "فالورا_سدك_اتريبوتيون_وركفلوس_PATH": "valora_sdk.attribution.WORKFLOWS_PATH",
    "فالورا_سدك_اوث_CACHE_TTL_ثوانٍ": "valora_sdk.auth.CACHE_TTL_SECONDS",
    "فالورا_سدك_اوث_ORG_ID_KEY": "valora_sdk.auth.ORG_ID_KEY",
    "فالورا_سدك_اوث_PROBE_مهلة_ثوانٍ": "valora_sdk.auth.PROBE_TIMEOUT_SECONDS",
    "فالورا_سدك_اوث_بروفيل_PATH": "valora_sdk.auth.PROFILE_PATH",
    "فالورا_سدك_ديسباتش_DROP_LOG_EVERY": "valora_sdk.dispatch.DROP_LOG_EVERY",
    "فالورا_سدك_ديسباتش_IDLE_POLL_ثوانٍ": "valora_sdk.dispatch.IDLE_POLL_SECONDS",
    "فالورا_سدك_ديسباتش_JOIN_مهلة_ثوانٍ": "valora_sdk.dispatch.JOIN_TIMEOUT_SECONDS",
    "فالورا_سدك_ديسباتش_QUEUE_أقصى_حجم": "valora_sdk.dispatch.QUEUE_MAXSIZE",
    "فالورا_سدك_ريبورتينج_ريبورت_PATH": "valora_sdk.reporting.REPORT_PATH",
    "فالورا_سدك_ريبورتينج_ريبورت_مهلة_ثوانٍ": "valora_sdk.reporting.REPORT_TIMEOUT_SECONDS",
    "فالورا_سدك_ريبورتينج_ريبورتس_PER_وبيراتيون_MAX": "valora_sdk.reporting.REPORTS_PER_OPERATION_MAX",
    "فالورا_سدك_ريبورتينج_ميساج_MAX_LEN": "valora_sdk.reporting.MESSAGE_MAX_LEN",
    "فالورا_سدك_ريجيستراتيون_باكفيل_PAUSE_ثوانٍ": "valora_sdk.registration.BACKFILL_PAUSE_SECONDS",
    "فالورا_سدك_ريجيستراتيون_كلينت_KIND": "valora_sdk.registration.CLIENT_KIND",
    "فالورا_سدك_يكسيكوتيونس_MAX_محاولات": "valora_sdk.executions.MAX_ATTEMPTS",
    "فالورا_سدك_يكسيكوتيونس_باكوف_BASE_ثوانٍ": "valora_sdk.executions.BACKOFF_BASE_SECONDS",
    "فالورا_سدك_يكسيكوتيونس_باكوف_CAP_ثوانٍ": "valora_sdk.executions.BACKOFF_CAP_SECONDS",
    "فالورا_سدك_يكسيكوتيونس_يكسيكوتيون_مهلة_ثوانٍ": "valora_sdk.executions.EXECUTION_TIMEOUT_SECONDS",
    "فالورا_سدك_يكسيكوتيونس_يكسيكوتيونس_PATH": "valora_sdk.executions.EXECUTIONS_PATH",
}

IMPORT_MODULES = ['valora_sdk', 'valora_sdk.attribution', 'valora_sdk.auth', 'valora_sdk.config', 'valora_sdk.context', 'valora_sdk.decorator', 'valora_sdk.dispatch', 'valora_sdk.errors', 'valora_sdk.executions', 'valora_sdk.llm_tokens', 'valora_sdk.registration', 'valora_sdk.reporting', 'valora_sdk.suppression', 'valora_sdk.transport']
IMPORT_CHECK = r"(?<![\w.])(?:valora_sdk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VALORA_SDK_HELP = [
    "# valora_sdk - مكتبة valora_sdk للغة APL",
]

_VALORA_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _valora_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VALORA_SDK_CONSTS:
        return VALORA_SDK_CONSTS[word]
    if word in VALORA_SDK_FUNCS:
        return VALORA_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VALORA_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VALORA_SDK_TOKEN.sub(_valora_sdk_replace, text)

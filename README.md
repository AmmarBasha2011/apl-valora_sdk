Last updated: 2026-12-07

# مكتبة valora_sdk للغة APL

مكتبة valora_sdk للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `valora_sdk`.

## التثبيت

```
عمار مكتبة تحميل valora_sdk
```

أو من داخل مشروعك:

```apl
استورد valora_sdk
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `valora_sdk`، فلازم تكون متسطبة:

```
pip install valora-sdk
```

## الكلمات اللي بتضيفها

**86 عنصراً عربياً** (الدوال: 58، الثوابت: 28).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فالورا_سدك_إعداد_حمّل_إعداد` | `valora_sdk.config.load_config` | دالة |
| `فالورا_سدك_اتريبوتيون_إنشاء_ينتيتي` | `valora_sdk.attribution.create_entity` | دالة |
| `فالورا_سدك_اتريبوتيون_بويلد_يكسيكوتيون_بيلود` | `valora_sdk.attribution.build_execution_payload` | دالة |
| `فالورا_سدك_اتريبوتيون_جات_كلينت_قيمة` | `valora_sdk.attribution.gate_client_value` | دالة |
| `فالورا_سدك_اتريبوتيون_ديريف_يكستيرنال_يد` | `valora_sdk.attribution.derive_external_id` | دالة |
| `فالورا_سدك_اتريبوتيون_سلوجيفي` | `valora_sdk.attribution.slugify` | دالة |
| `فالورا_سدك_اتريبوتيون_ضبط_كلينت` | `valora_sdk.attribution.set_client` | دالة |
| `فالورا_سدك_اتريبوتيون_نامينج` | `valora_sdk.attribution.naming` | دالة |
| `فالورا_سدك_اتريبوتيون_نورماليز_الياس` | `valora_sdk.attribution.normalize_alias` | دالة |
| `فالورا_سدك_اتريبوتيون_يكستيرنال_يد_فور` | `valora_sdk.attribution.external_id_for` | دالة |
| `فالورا_سدك_اوث_جلب_ورجانيزاتيون_يد` | `valora_sdk.auth.get_organization_id` | دالة |
| `فالورا_سدك_اوث_ينسور_اوثينتيكاتيد` | `valora_sdk.auth.ensure_authenticated` | دالة |
| `فالورا_سدك_ترانسبورت_باتش` | `valora_sdk.transport.patch` | دالة |
| `فالورا_سدك_ترانسبورت_بوست` | `valora_sdk.transport.post` | دالة |
| `فالورا_سدك_ترانسبورت_جلب` | `valora_sdk.transport.get` | دالة |
| `فالورا_سدك_ترانسبورت_هتب_ريسبونس` | `valora_sdk.transport.HttpResponse` | دالة |
| `فالورا_سدك_ديسباتش_فلوش` | `valora_sdk.dispatch.flush` | دالة |
| `فالورا_سدك_ديسباتش_ينكويوي` | `valora_sdk.dispatch.enqueue` | دالة |
| `فالورا_سدك_ريبورتينج_ريبورت_سوبريسيد_خطأ` | `valora_sdk.reporting.report_suppressed_error` | دالة |
| `فالورا_سدك_ريجيستراتيون_باكفيل_سوماري` | `valora_sdk.registration.BackfillSummary` | دالة |
| `فالورا_سدك_ريجيستراتيون_ريجيستير_كلينت` | `valora_sdk.registration.register_client` | دالة |
| `فالورا_سدك_ريجيستراتيون_ريجيستير_كلينتس` | `valora_sdk.registration.register_clients` | دالة |
| `فالورا_سدك_سوبريسيون_سوبريس_سدك_يرورس` | `valora_sdk.suppression.suppress_sdk_errors` | دالة |
| `فالورا_سدك_كونتيكست_أي_ريكوردينج` | `valora_sdk.context.any_recording` | دالة |
| `فالورا_سدك_كونتيكست_ريكوردينج` | `valora_sdk.context.recording` | دالة |
| `فالورا_سدك_كونتيكست_كارينج` | `valora_sdk.context.carrying` | دالة |
| `فالورا_سدك_كونتيكست_كورينت` | `valora_sdk.context.current` | دالة |
| `فالورا_سدك_كونتيكست_نو` | `valora_sdk.context.now` | دالة |
| `فالورا_سدك_كونتيكست_يكسيكوتيون` | `valora_sdk.context.Execution` | دالة |
| `فالورا_سدك_كونتيكست_يكسيكوتيون_ستامب` | `valora_sdk.context.Execution.stamp` | دالة |
| `فالورا_سدك_لم_توكينس_افتح_AI_ادابتير` | `valora_sdk.llm_tokens.OpenAIAdapter` | دالة |
| `فالورا_سدك_لم_توكينس_افتح_AI_ادابتير_ريكويست_فيلدس` | `valora_sdk.llm_tokens.OpenAIAdapter.request_fields` | دالة |
| `فالورا_سدك_لم_توكينس_افتح_AI_ادابتير_هل_تدفق` | `valora_sdk.llm_tokens.OpenAIAdapter.is_stream` | دالة |
| `فالورا_سدك_لم_توكينس_افتح_AI_ادابتير_وسابل` | `valora_sdk.llm_tokens.OpenAIAdapter.usable` | دالة |
| `فالورا_سدك_لم_توكينس_افتح_AI_ادابتير_يكستراكت` | `valora_sdk.llm_tokens.OpenAIAdapter.extract` | دالة |
| `فالورا_سدك_لم_توكينس_افتح_AI_يمبيدينجس_ادابتير` | `valora_sdk.llm_tokens.OpenAIEmbeddingsAdapter` | دالة |
| `فالورا_سدك_لم_توكينس_افتح_AI_يمبيدينجس_ادابتير_يكستراكت` | `valora_sdk.llm_tokens.OpenAIEmbeddingsAdapter.extract` | دالة |
| `فالورا_سدك_لم_توكينس_انثروبيك_ادابتير` | `valora_sdk.llm_tokens.AnthropicAdapter` | دالة |
| `فالورا_سدك_لم_توكينس_انثروبيك_ادابتير_ريكويست_فيلدس` | `valora_sdk.llm_tokens.AnthropicAdapter.request_fields` | دالة |
| `فالورا_سدك_لم_توكينس_انثروبيك_ادابتير_وسابل` | `valora_sdk.llm_tokens.AnthropicAdapter.usable` | دالة |
| `فالورا_سدك_لم_توكينس_انثروبيك_ادابتير_يكستراكت` | `valora_sdk.llm_tokens.AnthropicAdapter.extract` | دالة |
| `فالورا_سدك_لم_توكينس_جيميني_ادابتير` | `valora_sdk.llm_tokens.GeminiAdapter` | دالة |
| `فالورا_سدك_لم_توكينس_جيميني_ادابتير_ريكويست_فيلدس` | `valora_sdk.llm_tokens.GeminiAdapter.request_fields` | دالة |
| `فالورا_سدك_لم_توكينس_جيميني_ادابتير_وسابل` | `valora_sdk.llm_tokens.GeminiAdapter.usable` | دالة |
| `فالورا_سدك_لم_توكينس_جيميني_ادابتير_يكستراكت` | `valora_sdk.llm_tokens.GeminiAdapter.extract` | دالة |
| `فالورا_سدك_لم_توكينس_ينستال` | `valora_sdk.llm_tokens.install` | دالة |
| `فالورا_سدك_لم_توكينس_ينسور_ينستاليد` | `valora_sdk.llm_tokens.ensure_installed` | دالة |
| `فالورا_سدك_مزخرف_تراك` | `valora_sdk.decorator.track` | دالة |
| `فالورا_سدك_يرورس_اوثينتيكاتيون_خطأ` | `valora_sdk.errors.AuthenticationError` | دالة |
| `فالورا_سدك_يرورس_ترانسبورت_خطأ` | `valora_sdk.errors.TransportError` | دالة |
| `فالورا_سدك_يرورس_ريسولوتيون_خطأ` | `valora_sdk.errors.ResolutionError` | دالة |
| `فالورا_سدك_يرورس_فالورا_خطأ` | `valora_sdk.errors.ValoraError` | دالة |
| `فالورا_سدك_يرورس_كونفيجوراتيون_خطأ` | `valora_sdk.errors.ConfigurationError` | دالة |
| `فالورا_سدك_يرورس_يكسيكوتيون_خطأ` | `valora_sdk.errors.ExecutionError` | دالة |
| `فالورا_سدك_يرورس_ينسترومينتاتيون_جاب` | `valora_sdk.errors.InstrumentationGap` | دالة |
| `فالورا_سدك_يكسيكوتيونس_اتاتش_توكينس` | `valora_sdk.executions.attach_tokens` | دالة |
| `فالورا_سدك_يكسيكوتيونس_توكين_اتاتش` | `valora_sdk.executions.TokenAttach` | دالة |
| `فالورا_سدك_يكسيكوتيونس_سيند` | `valora_sdk.executions.send` | دالة |
| `فالورا_سدك_إعداد_API_KEY_ENV` | `valora_sdk.config.API_KEY_ENV` | ثابت |
| `فالورا_سدك_إعداد_BASE_URL_ENV` | `valora_sdk.config.BASE_URL_ENV` | ثابت |
| `فالورا_سدك_اتريبوتيون_HASH_طول` | `valora_sdk.attribution.HASH_LENGTH` | ثابت |
| `فالورا_سدك_اتريبوتيون_MAX_SLUG_طول` | `valora_sdk.attribution.MAX_SLUG_LENGTH` | ثابت |
| `فالورا_سدك_اتريبوتيون_MAX_يكستيرنال_ID_طول` | `valora_sdk.attribution.MAX_EXTERNAL_ID_LENGTH` | ثابت |
| `فالورا_سدك_اتريبوتيون_إنشاء_مهلة_ثوانٍ` | `valora_sdk.attribution.CREATE_TIMEOUT_SECONDS` | ثابت |
| `فالورا_سدك_اتريبوتيون_ريسولوتيون_CACHE_أقصى_حجم` | `valora_sdk.attribution.RESOLUTION_CACHE_MAXSIZE` | ثابت |
| `فالورا_سدك_اتريبوتيون_كلينتس_PATH` | `valora_sdk.attribution.CLIENTS_PATH` | ثابت |
| `فالورا_سدك_اتريبوتيون_وركفلوس_PATH` | `valora_sdk.attribution.WORKFLOWS_PATH` | ثابت |
| `فالورا_سدك_اوث_CACHE_TTL_ثوانٍ` | `valora_sdk.auth.CACHE_TTL_SECONDS` | ثابت |
| `فالورا_سدك_اوث_ORG_ID_KEY` | `valora_sdk.auth.ORG_ID_KEY` | ثابت |
| `فالورا_سدك_اوث_PROBE_مهلة_ثوانٍ` | `valora_sdk.auth.PROBE_TIMEOUT_SECONDS` | ثابت |
| `فالورا_سدك_اوث_بروفيل_PATH` | `valora_sdk.auth.PROFILE_PATH` | ثابت |
| `فالورا_سدك_ديسباتش_DROP_LOG_EVERY` | `valora_sdk.dispatch.DROP_LOG_EVERY` | ثابت |
| `فالورا_سدك_ديسباتش_IDLE_POLL_ثوانٍ` | `valora_sdk.dispatch.IDLE_POLL_SECONDS` | ثابت |
| `فالورا_سدك_ديسباتش_JOIN_مهلة_ثوانٍ` | `valora_sdk.dispatch.JOIN_TIMEOUT_SECONDS` | ثابت |
| `فالورا_سدك_ديسباتش_QUEUE_أقصى_حجم` | `valora_sdk.dispatch.QUEUE_MAXSIZE` | ثابت |
| `فالورا_سدك_ريبورتينج_ريبورت_PATH` | `valora_sdk.reporting.REPORT_PATH` | ثابت |
| `فالورا_سدك_ريبورتينج_ريبورت_مهلة_ثوانٍ` | `valora_sdk.reporting.REPORT_TIMEOUT_SECONDS` | ثابت |
| `فالورا_سدك_ريبورتينج_ريبورتس_PER_وبيراتيون_MAX` | `valora_sdk.reporting.REPORTS_PER_OPERATION_MAX` | ثابت |
| `فالورا_سدك_ريبورتينج_ميساج_MAX_LEN` | `valora_sdk.reporting.MESSAGE_MAX_LEN` | ثابت |
| `فالورا_سدك_ريجيستراتيون_باكفيل_PAUSE_ثوانٍ` | `valora_sdk.registration.BACKFILL_PAUSE_SECONDS` | ثابت |
| `فالورا_سدك_ريجيستراتيون_كلينت_KIND` | `valora_sdk.registration.CLIENT_KIND` | ثابت |
| `فالورا_سدك_يكسيكوتيونس_MAX_محاولات` | `valora_sdk.executions.MAX_ATTEMPTS` | ثابت |
| `فالورا_سدك_يكسيكوتيونس_باكوف_BASE_ثوانٍ` | `valora_sdk.executions.BACKOFF_BASE_SECONDS` | ثابت |
| `فالورا_سدك_يكسيكوتيونس_باكوف_CAP_ثوانٍ` | `valora_sdk.executions.BACKOFF_CAP_SECONDS` | ثابت |
| `فالورا_سدك_يكسيكوتيونس_يكسيكوتيون_مهلة_ثوانٍ` | `valora_sdk.executions.EXECUTION_TIMEOUT_SECONDS` | ثابت |
| `فالورا_سدك_يكسيكوتيونس_يكسيكوتيونس_PATH` | `valora_sdk.executions.EXECUTIONS_PATH` | ثابت |

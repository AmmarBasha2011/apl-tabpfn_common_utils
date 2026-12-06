"""مولّد تلقائياً — مكتبة tabpfn_common_utils لـ APL.

مكتبة tabpfn_common_utils للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tabpfn_common_utils، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TABPFN_COMMON_UTILS_FUNCS = {
    "تابفن_كومون_وتيلس_تيليميتري_كور_إعداد_دونلود_إعداد": "tabpfn_common_utils.telemetry.core.config.download_config",
    "تابفن_كومون_وتيلس_تيليميتري_كور_حالة_جلب_بروبيرتي": "tabpfn_common_utils.telemetry.core.state.get_property",
    "تابفن_كومون_وتيلس_تيليميتري_كور_حالة_حمّل_حالة": "tabpfn_common_utils.telemetry.core.state.load_state",
    "تابفن_كومون_وتيلس_تيليميتري_كور_حالة_ساف_حالة": "tabpfn_common_utils.telemetry.core.state.save_state",
    "تابفن_كومون_وتيلس_تيليميتري_كور_حالة_ضبط_بروبيرتي": "tabpfn_common_utils.telemetry.core.state.set_property",
    "تابفن_كومون_وتيلس_تيليميتري_كور_ديكوراتورس_تراك_موديل_استدعاء": "tabpfn_common_utils.telemetry.core.decorators.track_model_call",
    "تابفن_كومون_وتيلس_تيليميتري_كور_ديكوراتورس_جلب_كورينت_يكستينسيون": "tabpfn_common_utils.telemetry.core.decorators.get_current_extension",
    "تابفن_كومون_وتيلس_تيليميتري_كور_ديكوراتورس_جلب_موديل_إعداد": "tabpfn_common_utils.telemetry.core.decorators.get_model_config",
    "تابفن_كومون_وتيلس_تيليميتري_كور_ديكوراتورس_جلب_ينيت_بارامس": "tabpfn_common_utils.telemetry.core.decorators.get_init_params",
    "تابفن_كومون_وتيلس_تيليميتري_كور_ديكوراتورس_ضبط_موديل_إعداد": "tabpfn_common_utils.telemetry.core.decorators.set_model_config",
    "تابفن_كومون_وتيلس_تيليميتري_كور_ديكوراتورس_ضبط_يكستينسيون": "tabpfn_common_utils.telemetry.core.decorators.set_extension",
    "تابفن_كومون_وتيلس_تيليميتري_كور_ديكوراتورس_ضبط_ينيت_بارامس": "tabpfn_common_utils.telemetry.core.decorators.set_init_params",
    "تابفن_كومون_وتيلس_تيليميتري_كور_رونتيم_جلب_يكسيكوتيون_كونتيكست": "tabpfn_common_utils.telemetry.core.runtime.get_execution_context",
    "تابفن_كومون_وتيلس_تيليميتري_كور_رونتيم_يكسيكوتيون_كونتيكست": "tabpfn_common_utils.telemetry.core.runtime.ExecutionContext",
    "تابفن_كومون_وتيلس_تيليميتري_كور_سيرفيك_كابتور_يفينت": "tabpfn_common_utils.telemetry.core.service.capture_event",
    "تابفن_كومون_وتيلس_تيليميتري_كور_يفينتس_أساس_تيليميتري_يفينت": "tabpfn_common_utils.telemetry.core.events.BaseTelemetryEvent",
    "تابفن_كومون_وتيلس_تيليميتري_كور_يفينتس_بريديكت_يفينت": "tabpfn_common_utils.telemetry.core.events.PredictEvent",
    "تابفن_كومون_وتيلس_تيليميتري_كور_يفينتس_بينج_يفينت": "tabpfn_common_utils.telemetry.core.events.PingEvent",
    "تابفن_كومون_وتيلس_تيليميتري_كور_يفينتس_داتاسيت_يفينت": "tabpfn_common_utils.telemetry.core.events.DatasetEvent",
    "تابفن_كومون_وتيلس_تيليميتري_كور_يفينتس_سيسيون_يفينت": "tabpfn_common_utils.telemetry.core.events.SessionEvent",
    "تابفن_كومون_وتيلس_تيليميتري_كور_يفينتس_فيت_يفينت": "tabpfn_common_utils.telemetry.core.events.FitEvent",
    "تابفن_كومون_وتيلس_تيليميتري_كور_يفينتس_موديل_استدعاء_يفينت": "tabpfn_common_utils.telemetry.core.events.ModelCallEvent",
    "تابفن_كومون_وتيلس_تيليميتري_كور_يفينتس_موديل_حمّل_يفينت": "tabpfn_common_utils.telemetry.core.events.ModelLoadEvent",
    "تابفن_كومون_وتيلس_تيليميتري_كور_يفينتس_يكستينسيون_ينتري_يفينت": "tabpfn_common_utils.telemetry.core.events.ExtensionEntryEvent",
    "تابفن_كومون_وتيلس_تيليميتري_ينتيراكتيف_فلوس_بينج": "tabpfn_common_utils.telemetry.interactive.flows.ping",
    "تابفن_كومون_وتيلس_تيليميتري_ينتيراكتيف_فلوس_كابتور_سيسيون": "tabpfn_common_utils.telemetry.interactive.flows.capture_session",
    "تابفن_كومون_وتيلس_تيليميتري_ينتيراكتيف_فلوس_وبت_ين": "tabpfn_common_utils.telemetry.interactive.flows.opt_in",
    "تابفن_كومون_وتيلس_ريجريسيون_بريد_نتيجة_ريجريسيون_بريديكت_نتيجة": "tabpfn_common_utils.regression_pred_result.RegressionPredictResult",
    "تابفن_كومون_وتيلس_ريجريسيون_بريد_نتيجة_ريجريسيون_بريديكت_نتيجة_إلى_باسيك_ريبريسينتاتيون": "tabpfn_common_utils.regression_pred_result.RegressionPredictResult.to_basic_representation",
    "تابفن_كومون_وتيلس_ريجريسيون_بريد_نتيجة_ريجريسيون_بريديكت_نتيجة_فروم_باسيك_ريبريسينتاتيون": "tabpfn_common_utils.regression_pred_result.RegressionPredictResult.from_basic_representation",
    "تابفن_كومون_وتيلس_وتيلس_إلى_هتبكس_بوست_ملف_فورمات": "tabpfn_common_utils.utils.to_httpx_post_file_format",
    "تابفن_كومون_وتيلس_وتيلس_إلى_وث_ريكويست_فورم": "tabpfn_common_utils.utils.to_oauth_request_form",
    "تابفن_كومون_وتيلس_وتيلس_اسيرت_ي_بريد_بروبا_هل_فاليد": "tabpfn_common_utils.utils.assert_y_pred_proba_is_valid",
    "تابفن_كومون_وتيلس_وتيلس_بريبروسيسور_إعداد": "tabpfn_common_utils.utils.PreprocessorConfig",
    "تابفن_كومون_وتيلس_وتيلس_بريبروسيسور_إعداد_إلى_قاموس": "tabpfn_common_utils.utils.PreprocessorConfig.to_dict",
    "تابفن_كومون_وتيلس_وتيلس_جلب_داتاسيت_ويث_سبيسيفيك_حجم": "tabpfn_common_utils.utils.get_dataset_with_specific_size",
    "تابفن_كومون_وتيلس_وتيلس_جلب_يكسامبل_داتاسيت": "tabpfn_common_utils.utils.get_example_dataset",
    "تابفن_كومون_وتيلس_وتيلس_سيرياليز_إلى_كسف_فورماتيد_بايتات": "tabpfn_common_utils.utils.serialize_to_csv_formatted_bytes",
    "تابفن_كومون_وتيلس_وتيلس_سينجليتون": "tabpfn_common_utils.utils.Singleton",
    "تابفن_كومون_وتيلس_وتيلس_سينجليتون_2": "tabpfn_common_utils.utils.singleton",
    "تابفن_كومون_وتيلس_وتيلس_شاب_من": "tabpfn_common_utils.utils.shape_of",
    "تابفن_كومون_وتيلس_وتيلس_مدة_حياة_ذاكرة_مؤقتة": "tabpfn_common_utils.utils.ttl_cache",
    "تابفن_كومون_وتيلس_يكسبينس_يستيماتيون_يستيمات_دوراتيون": "tabpfn_common_utils.expense_estimation.estimate_duration",
}

TABPFN_COMMON_UTILS_CONSTS = {
    "تابفن_كومون_وتيلس_تيليميتري_كور_حالة_APP": "tabpfn_common_utils.telemetry.core.state.APP",
    "تابفن_كومون_وتيلس_تيليميتري_كور_حالة_فيلينام": "tabpfn_common_utils.telemetry.core.state.FILENAME",
    "تابفن_كومون_وتيلس_تيليميتري_كور_حالة_فيندور": "tabpfn_common_utils.telemetry.core.state.VENDOR",
    "تابفن_كومون_وتيلس_يكسبينس_يستيماتيون_فيرتيكس_GPU_عامل": "tabpfn_common_utils.expense_estimation.VERTEX_GPU_FACTOR",
}

IMPORT_MODULES = ['tabpfn_common_utils', 'tabpfn_common_utils.expense_estimation', 'tabpfn_common_utils.regression_pred_result', 'tabpfn_common_utils.telemetry.core.config', 'tabpfn_common_utils.telemetry.core.decorators', 'tabpfn_common_utils.telemetry.core.events', 'tabpfn_common_utils.telemetry.core.runtime', 'tabpfn_common_utils.telemetry.core.service', 'tabpfn_common_utils.telemetry.core.state', 'tabpfn_common_utils.telemetry.interactive.flows', 'tabpfn_common_utils.utils']
IMPORT_CHECK = r"(?<![\w.])(?:tabpfn_common_utils)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TABPFN_COMMON_UTILS_HELP = [
    "# tabpfn_common_utils - مكتبة tabpfn_common_utils للغة APL",
]

_TABPFN_COMMON_UTILS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tabpfn_common_utils_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TABPFN_COMMON_UTILS_CONSTS:
        return TABPFN_COMMON_UTILS_CONSTS[word]
    if word in TABPFN_COMMON_UTILS_FUNCS:
        return TABPFN_COMMON_UTILS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TABPFN_COMMON_UTILS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TABPFN_COMMON_UTILS_TOKEN.sub(_tabpfn_common_utils_replace, text)

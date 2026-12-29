Last updated: 2026-12-06

# مكتبة tabpfn_common_utils للغة APL

مكتبة tabpfn_common_utils للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tabpfn_common_utils`.

## التثبيت

```
عمار مكتبة تحميل tabpfn_common_utils
```

أو من داخل مشروعك:

```apl
استورد tabpfn_common_utils
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tabpfn_common_utils`، فلازم تكون متسطبة:

```
pip install tabpfn-common-utils
```

## الكلمات اللي بتضيفها

**47 عنصراً عربياً** (الدوال: 43، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تابفن_كومون_وتيلس_تيليميتري_كور_إعداد_دونلود_إعداد` | `tabpfn_common_utils.telemetry.core.config.download_config` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_حالة_جلب_بروبيرتي` | `tabpfn_common_utils.telemetry.core.state.get_property` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_حالة_حمّل_حالة` | `tabpfn_common_utils.telemetry.core.state.load_state` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_حالة_ساف_حالة` | `tabpfn_common_utils.telemetry.core.state.save_state` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_حالة_ضبط_بروبيرتي` | `tabpfn_common_utils.telemetry.core.state.set_property` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_ديكوراتورس_تراك_موديل_استدعاء` | `tabpfn_common_utils.telemetry.core.decorators.track_model_call` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_ديكوراتورس_جلب_كورينت_يكستينسيون` | `tabpfn_common_utils.telemetry.core.decorators.get_current_extension` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_ديكوراتورس_جلب_موديل_إعداد` | `tabpfn_common_utils.telemetry.core.decorators.get_model_config` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_ديكوراتورس_جلب_ينيت_بارامس` | `tabpfn_common_utils.telemetry.core.decorators.get_init_params` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_ديكوراتورس_ضبط_موديل_إعداد` | `tabpfn_common_utils.telemetry.core.decorators.set_model_config` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_ديكوراتورس_ضبط_يكستينسيون` | `tabpfn_common_utils.telemetry.core.decorators.set_extension` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_ديكوراتورس_ضبط_ينيت_بارامس` | `tabpfn_common_utils.telemetry.core.decorators.set_init_params` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_رونتيم_جلب_يكسيكوتيون_كونتيكست` | `tabpfn_common_utils.telemetry.core.runtime.get_execution_context` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_رونتيم_يكسيكوتيون_كونتيكست` | `tabpfn_common_utils.telemetry.core.runtime.ExecutionContext` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_سيرفيك_كابتور_يفينت` | `tabpfn_common_utils.telemetry.core.service.capture_event` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_يفينتس_أساس_تيليميتري_يفينت` | `tabpfn_common_utils.telemetry.core.events.BaseTelemetryEvent` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_يفينتس_بريديكت_يفينت` | `tabpfn_common_utils.telemetry.core.events.PredictEvent` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_يفينتس_بينج_يفينت` | `tabpfn_common_utils.telemetry.core.events.PingEvent` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_يفينتس_داتاسيت_يفينت` | `tabpfn_common_utils.telemetry.core.events.DatasetEvent` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_يفينتس_سيسيون_يفينت` | `tabpfn_common_utils.telemetry.core.events.SessionEvent` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_يفينتس_فيت_يفينت` | `tabpfn_common_utils.telemetry.core.events.FitEvent` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_يفينتس_موديل_استدعاء_يفينت` | `tabpfn_common_utils.telemetry.core.events.ModelCallEvent` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_يفينتس_موديل_حمّل_يفينت` | `tabpfn_common_utils.telemetry.core.events.ModelLoadEvent` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_يفينتس_يكستينسيون_ينتري_يفينت` | `tabpfn_common_utils.telemetry.core.events.ExtensionEntryEvent` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_ينتيراكتيف_فلوس_بينج` | `tabpfn_common_utils.telemetry.interactive.flows.ping` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_ينتيراكتيف_فلوس_كابتور_سيسيون` | `tabpfn_common_utils.telemetry.interactive.flows.capture_session` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_ينتيراكتيف_فلوس_وبت_ين` | `tabpfn_common_utils.telemetry.interactive.flows.opt_in` | دالة |
| `تابفن_كومون_وتيلس_ريجريسيون_بريد_نتيجة_ريجريسيون_بريديكت_نتيجة` | `tabpfn_common_utils.regression_pred_result.RegressionPredictResult` | دالة |
| `تابفن_كومون_وتيلس_ريجريسيون_بريد_نتيجة_ريجريسيون_بريديكت_نتيجة_إلى_باسيك_ريبريسينتاتيون` | `tabpfn_common_utils.regression_pred_result.RegressionPredictResult.to_basic_representation` | دالة |
| `تابفن_كومون_وتيلس_ريجريسيون_بريد_نتيجة_ريجريسيون_بريديكت_نتيجة_فروم_باسيك_ريبريسينتاتيون` | `tabpfn_common_utils.regression_pred_result.RegressionPredictResult.from_basic_representation` | دالة |
| `تابفن_كومون_وتيلس_وتيلس_إلى_هتبكس_بوست_ملف_فورمات` | `tabpfn_common_utils.utils.to_httpx_post_file_format` | دالة |
| `تابفن_كومون_وتيلس_وتيلس_إلى_وث_ريكويست_فورم` | `tabpfn_common_utils.utils.to_oauth_request_form` | دالة |
| `تابفن_كومون_وتيلس_وتيلس_اسيرت_ي_بريد_بروبا_هل_فاليد` | `tabpfn_common_utils.utils.assert_y_pred_proba_is_valid` | دالة |
| `تابفن_كومون_وتيلس_وتيلس_بريبروسيسور_إعداد` | `tabpfn_common_utils.utils.PreprocessorConfig` | دالة |
| `تابفن_كومون_وتيلس_وتيلس_بريبروسيسور_إعداد_إلى_قاموس` | `tabpfn_common_utils.utils.PreprocessorConfig.to_dict` | دالة |
| `تابفن_كومون_وتيلس_وتيلس_جلب_داتاسيت_ويث_سبيسيفيك_حجم` | `tabpfn_common_utils.utils.get_dataset_with_specific_size` | دالة |
| `تابفن_كومون_وتيلس_وتيلس_جلب_يكسامبل_داتاسيت` | `tabpfn_common_utils.utils.get_example_dataset` | دالة |
| `تابفن_كومون_وتيلس_وتيلس_سيرياليز_إلى_كسف_فورماتيد_بايتات` | `tabpfn_common_utils.utils.serialize_to_csv_formatted_bytes` | دالة |
| `تابفن_كومون_وتيلس_وتيلس_سينجليتون` | `tabpfn_common_utils.utils.Singleton` | دالة |
| `تابفن_كومون_وتيلس_وتيلس_سينجليتون_2` | `tabpfn_common_utils.utils.singleton` | دالة |
| `تابفن_كومون_وتيلس_وتيلس_شاب_من` | `tabpfn_common_utils.utils.shape_of` | دالة |
| `تابفن_كومون_وتيلس_وتيلس_مدة_حياة_ذاكرة_مؤقتة` | `tabpfn_common_utils.utils.ttl_cache` | دالة |
| `تابفن_كومون_وتيلس_يكسبينس_يستيماتيون_يستيمات_دوراتيون` | `tabpfn_common_utils.expense_estimation.estimate_duration` | دالة |
| `تابفن_كومون_وتيلس_تيليميتري_كور_حالة_APP` | `tabpfn_common_utils.telemetry.core.state.APP` | ثابت |
| `تابفن_كومون_وتيلس_تيليميتري_كور_حالة_فيلينام` | `tabpfn_common_utils.telemetry.core.state.FILENAME` | ثابت |
| `تابفن_كومون_وتيلس_تيليميتري_كور_حالة_فيندور` | `tabpfn_common_utils.telemetry.core.state.VENDOR` | ثابت |
| `تابفن_كومون_وتيلس_يكسبينس_يستيماتيون_فيرتيكس_GPU_عامل` | `tabpfn_common_utils.expense_estimation.VERTEX_GPU_FACTOR` | ثابت |

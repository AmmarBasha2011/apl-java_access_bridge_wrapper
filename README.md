Last updated: 2026-12-06

# مكتبة java_access_bridge_wrapper للغة APL

مكتبة JABWrapper للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `JABWrapper`.

## التثبيت

```
عمار مكتبة تحميل java_access_bridge_wrapper
```

أو من داخل مشروعك:

```apl
استورد JABWrapper
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `JABWrapper`، فلازم تكون متسطبة:

```
pip install java-access-bridge-wrapper
```

## الكلمات اللي بتضيفها

**38 عنصراً عربياً** (الدوال: 26، الثوابت: 12).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `JAB_غلاف_جاب_أنواع_اكسيس_بريدج_فيرسيون_معلومات` | `JABWrapper.jab_types.AccessBridgeVersionInfo` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_اكتيون_معلومات` | `JABWrapper.jab_types.AccessibleActionInfo` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_اكتيونس` | `JABWrapper.jab_types.AccessibleActions` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_اكتيونس_إلى_دو` | `JABWrapper.jab_types.AccessibleActionsToDo` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_تابل_سيل_معلومات` | `JABWrapper.jab_types.AccessibleTableCellInfo` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_تابل_معلومات` | `JABWrapper.jab_types.AccessibleTableInfo` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_ريلاتيون_ضبط_معلومات` | `JABWrapper.jab_types.AccessibleRelationSetInfo` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_ريلاتيون_معلومات` | `JABWrapper.jab_types.AccessibleRelationInfo` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_كونتيكست_معلومات` | `JABWrapper.jab_types.AccessibleContextInfo` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_مفتاح_بيندينج_معلومات` | `JABWrapper.jab_types.AccessibleKeyBindingInfo` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_مفتاح_بيندينجس` | `JABWrapper.jab_types.AccessibleKeyBindings` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_نص_اتريبوتيس_معلومات` | `JABWrapper.jab_types.AccessibleTextAttributesInfo` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_نص_ريكت_معلومات` | `JABWrapper.jab_types.AccessibleTextRectInfo` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_نص_سيليكتيون_معلومات` | `JABWrapper.jab_types.AccessibleTextSelectionInfo` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_نص_عناصر_معلومات` | `JABWrapper.jab_types.AccessibleTextItemsInfo` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_نص_معلومات` | `JABWrapper.jab_types.AccessibleTextInfo` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_هيبيرتيكست_معلومات` | `JABWrapper.jab_types.AccessibleHypertextInfo` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_هيبيرلينك_معلومات` | `JABWrapper.jab_types.AccessibleHyperlinkInfo` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_يكون_معلومات` | `JABWrapper.jab_types.AccessibleIconInfo` | دالة |
| `JAB_غلاف_جاب_أنواع_اكسيسيبل_يكونس` | `JABWrapper.jab_types.AccessibleIcons` | دالة |
| `JAB_غلاف_جاب_أنواع_جافا_وبجيكت` | `JABWrapper.jab_types.JavaObject` | دالة |
| `JAB_غلاف_جاب_أنواع_فيسيبل_تشيلدرين_معلومات` | `JABWrapper.jab_types.VisibleChildrenInfo` | دالة |
| `JAB_غلاف_وتيلس_إعادة_محاولة_رد_نداء` | `JABWrapper.utils.retry_callback` | دالة |
| `JAB_غلاف_وتيلس_ريليس_يفينت` | `JABWrapper.utils.ReleaseEvent` | دالة |
| `JAB_غلاف_وتيلس_سجل_يكسيك_وقت` | `JABWrapper.utils.log_exec_time` | دالة |
| `JAB_غلاف_وتيلس_سيرتش_يليمينت` | `JABWrapper.utils.SearchElement` | دالة |
| `JAB_غلاف_جاب_أنواع_MAX_ICON_INFO` | `JABWrapper.jab_types.MAX_ICON_INFO` | ثابت |
| `JAB_غلاف_جاب_أنواع_MAX_KEY_بيندينجس` | `JABWrapper.jab_types.MAX_KEY_BINDINGS` | ثابت |
| `JAB_غلاف_جاب_أنواع_MAX_TABLE_سيليكتيونس` | `JABWrapper.jab_types.MAX_TABLE_SELECTIONS` | ثابت |
| `JAB_غلاف_جاب_أنواع_MAX_اكتيون_INFO` | `JABWrapper.jab_types.MAX_ACTION_INFO` | ثابت |
| `JAB_غلاف_جاب_أنواع_MAX_اكتيونس_TO_DO` | `JABWrapper.jab_types.MAX_ACTIONS_TO_DO` | ثابت |
| `JAB_غلاف_جاب_أنواع_MAX_ريلاتيون_تارجيتس` | `JABWrapper.jab_types.MAX_RELATION_TARGETS` | ثابت |
| `JAB_غلاف_جاب_أنواع_MAX_ريلاتيونس` | `JABWrapper.jab_types.MAX_RELATIONS` | ثابت |
| `JAB_غلاف_جاب_أنواع_MAX_فيسيبل_تشيلدرين_COUNT` | `JABWrapper.jab_types.MAX_VISIBLE_CHILDREN_COUNT` | ثابت |
| `JAB_غلاف_جاب_أنواع_MAX_نص_SIZE` | `JABWrapper.jab_types.MAX_STRING_SIZE` | ثابت |
| `JAB_غلاف_جاب_أنواع_MAX_هيبيرلينكس` | `JABWrapper.jab_types.MAX_HYPERLINKS` | ثابت |
| `JAB_غلاف_جاب_أنواع_SHORT_نص_SIZE` | `JABWrapper.jab_types.SHORT_STRING_SIZE` | ثابت |
| `JAB_غلاف_وتيلس_رد_نداء_ريتريس` | `JABWrapper.utils.CALLBACK_RETRIES` | ثابت |

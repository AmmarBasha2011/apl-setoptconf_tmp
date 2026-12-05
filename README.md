# مكتبة setoptconf_tmp للغة APL

مكتبة setoptconf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `setoptconf`.

## التثبيت

```
عمار مكتبة تحميل setoptconf_tmp
```

أو من داخل مشروعك:

```apl
استورد setoptconf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `setoptconf`، فلازم تكون متسطبة:

```
pip install setoptconf-tmp
```

## الكلمات اللي بتضيفها

**69 عنصراً عربياً** (الدوال: 69، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سيتوبتكونف_إعداد_كونفيجوراتيون` | `setoptconf.config.Configuration` | دالة |
| `سيتوبتكونف_إعداد_كونفيجوراتيون_فاليدات` | `setoptconf.config.Configuration.validate` | دالة |
| `سيتوبتكونف_إعداد_كونفيجوراتيون_فاليدات_سيتينج` | `setoptconf.config.Configuration.validate_setting` | دالة |
| `سيتوبتكونف_استثناء_اقرأ_فقط_خطأ` | `setoptconf.exception.ReadOnlyError` | دالة |
| `سيتوبتكونف_استثناء_بيانات_نوع_خطأ` | `setoptconf.exception.DataTypeError` | دالة |
| `سيتوبتكونف_استثناء_ضبط_وبت_كونف_خطأ` | `setoptconf.exception.SetOptConfError` | دالة |
| `سيتوبتكونف_استثناء_ميسينج_ريكويريد_خطأ` | `setoptconf.exception.MissingRequiredError` | دالة |
| `سيتوبتكونف_استثناء_نامينج_خطأ` | `setoptconf.exception.NamingError` | دالة |
| `سيتوبتكونف_داتاتيب_بولين` | `setoptconf.datatype.Boolean` | دالة |
| `سيتوبتكونف_داتاتيب_بولين_سانيتيز` | `setoptconf.datatype.Boolean.sanitize` | دالة |
| `سيتوبتكونف_داتاتيب_بيانات_نوع` | `setoptconf.datatype.DataType` | دالة |
| `سيتوبتكونف_داتاتيب_بيانات_نوع_سانيتيز` | `setoptconf.datatype.DataType.sanitize` | دالة |
| `سيتوبتكونف_داتاتيب_بيانات_نوع_هل_فاليد` | `setoptconf.datatype.DataType.is_valid` | دالة |
| `سيتوبتكونف_داتاتيب_تشويك` | `setoptconf.datatype.Choice` | دالة |
| `سيتوبتكونف_داتاتيب_تشويك_سانيتيز` | `setoptconf.datatype.Choice.sanitize` | دالة |
| `سيتوبتكونف_داتاتيب_عشري` | `setoptconf.datatype.Float` | دالة |
| `سيتوبتكونف_داتاتيب_عشري_سانيتيز` | `setoptconf.datatype.Float.sanitize` | دالة |
| `سيتوبتكونف_داتاتيب_قائمة` | `setoptconf.datatype.List` | دالة |
| `سيتوبتكونف_داتاتيب_قائمة_سانيتيز` | `setoptconf.datatype.List.sanitize` | دالة |
| `سيتوبتكونف_داتاتيب_نص` | `setoptconf.datatype.String` | دالة |
| `سيتوبتكونف_داتاتيب_نص_سانيتيز` | `setoptconf.datatype.String.sanitize` | دالة |
| `سيتوبتكونف_داتاتيب_ينتيجير` | `setoptconf.datatype.Integer` | دالة |
| `سيتوبتكونف_داتاتيب_ينتيجير_سانيتيز` | `setoptconf.datatype.Integer.sanitize` | دالة |
| `سيتوبتكونف_ساورك_أساس_ساورك` | `setoptconf.source.base.Source` | دالة |
| `سيتوبتكونف_ساورك_أساس_ساورك_جلب_إعداد` | `setoptconf.source.base.Source.get_config` | دالة |
| `سيتوبتكونف_ساورك_جسونفيل_جسون_ملف_ساورك` | `setoptconf.source.jsonfile.JsonFileSource` | دالة |
| `سيتوبتكونف_ساورك_جسونفيل_جسون_ملف_ساورك_جلب_سيتينجس_فروم_ملف` | `setoptconf.source.jsonfile.JsonFileSource.get_settings_from_file` | دالة |
| `سيتوبتكونف_ساورك_فيليباسيد_إعداد_ديريكتوري` | `setoptconf.source.filebased.ConfigDirectory` | دالة |
| `سيتوبتكونف_ساورك_فيليباسيد_ديريكتوري_موديفير` | `setoptconf.source.filebased.DirectoryModifier` | دالة |
| `سيتوبتكونف_ساورك_فيليباسيد_ملف_باسيد_ساورك` | `setoptconf.source.filebased.FileBasedSource` | دالة |
| `سيتوبتكونف_ساورك_فيليباسيد_ملف_باسيد_ساورك_جلب_إعداد` | `setoptconf.source.filebased.FileBasedSource.get_config` | دالة |
| `سيتوبتكونف_ساورك_فيليباسيد_ملف_باسيد_ساورك_جلب_سيتينجس_فروم_ملف` | `setoptconf.source.filebased.FileBasedSource.get_settings_from_file` | دالة |
| `سيتوبتكونف_ساورك_فيليباسيد_هوم_ديريكتوري` | `setoptconf.source.filebased.HomeDirectory` | دالة |
| `سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك` | `setoptconf.source.commandline.CommandLineSource` | دالة |
| `سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_بويلد_ارجومينت` | `setoptconf.source.commandline.CommandLineSource.build_argument` | دالة |
| `سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_بويلد_بارسير` | `setoptconf.source.commandline.CommandLineSource.build_parser` | دالة |
| `سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_جلب_أعلام` | `setoptconf.source.commandline.CommandLineSource.get_flags` | دالة |
| `سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_جلب_إعداد` | `setoptconf.source.commandline.CommandLineSource.get_config` | دالة |
| `سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_جلب_افتراضي` | `setoptconf.source.commandline.CommandLineSource.get_default` | دالة |
| `سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_جلب_اكتيون` | `setoptconf.source.commandline.CommandLineSource.get_action` | دالة |
| `سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_جلب_تشويسيس` | `setoptconf.source.commandline.CommandLineSource.get_choices` | دالة |
| `سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_جلب_ديست` | `setoptconf.source.commandline.CommandLineSource.get_dest` | دالة |
| `سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_جلب_ميتافار` | `setoptconf.source.commandline.CommandLineSource.get_metavar` | دالة |
| `سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_جلب_نوع` | `setoptconf.source.commandline.CommandLineSource.get_type` | دالة |
| `سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_جلب_هيلب` | `setoptconf.source.commandline.CommandLineSource.get_help` | دالة |
| `سيتوبتكونف_ساورك_كونفيجفيل_إعداد_ملف_ساورك` | `setoptconf.source.configfile.ConfigFileSource` | دالة |
| `سيتوبتكونف_ساورك_كونفيجفيل_إعداد_ملف_ساورك_جلب_سيتينجس_فروم_ملف` | `setoptconf.source.configfile.ConfigFileSource.get_settings_from_file` | دالة |
| `سيتوبتكونف_ساورك_مابينج_مابينج_ساورك` | `setoptconf.source.mapping.MappingSource` | دالة |
| `سيتوبتكونف_ساورك_مابينج_مابينج_ساورك_جلب_إعداد` | `setoptconf.source.mapping.MappingSource.get_config` | دالة |
| `سيتوبتكونف_ساورك_مودوبج_مودول_ساورك` | `setoptconf.source.modobj.ModuleSource` | دالة |
| `سيتوبتكونف_ساورك_مودوبج_مودول_ساورك_جلب_إعداد` | `setoptconf.source.modobj.ModuleSource.get_config` | دالة |
| `سيتوبتكونف_ساورك_مودوبج_وبجيكت_ساورك` | `setoptconf.source.modobj.ObjectSource` | دالة |
| `سيتوبتكونف_ساورك_مودوبج_وبجيكت_ساورك_جلب_إعداد` | `setoptconf.source.modobj.ObjectSource.get_config` | دالة |
| `سيتوبتكونف_ساورك_ياملفيل_يامل_ملف_ساورك` | `setoptconf.source.yamlfile.YamlFileSource` | دالة |
| `سيتوبتكونف_ساورك_ياملفيل_يامل_ملف_ساورك_جلب_سيتينجس_فروم_ملف` | `setoptconf.source.yamlfile.YamlFileSource.get_settings_from_file` | دالة |
| `سيتوبتكونف_ساورك_ينفيرونمينت_ينفيرونمينت_فاريابل_ساورك` | `setoptconf.source.environment.EnvironmentVariableSource` | دالة |
| `سيتوبتكونف_ساورك_ينفيرونمينت_ينفيرونمينت_فاريابل_ساورك_جلب_إعداد` | `setoptconf.source.environment.EnvironmentVariableSource.get_config` | دالة |
| `سيتوبتكونف_ساورك_ينفيرونمينت_ينفيرونمينت_فاريابل_ساورك_جلب_سيتينج` | `setoptconf.source.environment.EnvironmentVariableSource.get_setting` | دالة |
| `سيتوبتكونف_سيتينج_بولين_سيتينج` | `setoptconf.setting.BooleanSetting` | دالة |
| `سيتوبتكونف_سيتينج_تشويك_سيتينج` | `setoptconf.setting.ChoiceSetting` | دالة |
| `سيتوبتكونف_سيتينج_سيتينج` | `setoptconf.setting.Setting` | دالة |
| `سيتوبتكونف_سيتينج_عشري_سيتينج` | `setoptconf.setting.FloatSetting` | دالة |
| `سيتوبتكونف_سيتينج_قائمة_سيتينج` | `setoptconf.setting.ListSetting` | دالة |
| `سيتوبتكونف_سيتينج_نص_سيتينج` | `setoptconf.setting.StringSetting` | دالة |
| `سيتوبتكونف_سيتينج_ينتيجير_سيتينج` | `setoptconf.setting.IntegerSetting` | دالة |
| `سيتوبتكونف_ماناجير_كونفيجوراتيون_ماناجير` | `setoptconf.manager.ConfigurationManager` | دالة |
| `سيتوبتكونف_ماناجير_كونفيجوراتيون_ماناجير_أضف` | `setoptconf.manager.ConfigurationManager.add` | دالة |
| `سيتوبتكونف_ماناجير_كونفيجوراتيون_ماناجير_ريتريف` | `setoptconf.manager.ConfigurationManager.retrieve` | دالة |
| `سيتوبتكونف_وتيل_كسف_إلى_قائمة` | `setoptconf.util.csv_to_list` | دالة |

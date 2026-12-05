"""مولّد تلقائياً — مكتبة setoptconf_tmp لـ APL.

مكتبة setoptconf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية setoptconf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SETOPTCONF_TMP_FUNCS = {
    "سيتوبتكونف_إعداد_كونفيجوراتيون": "setoptconf.config.Configuration",
    "سيتوبتكونف_إعداد_كونفيجوراتيون_فاليدات": "setoptconf.config.Configuration.validate",
    "سيتوبتكونف_إعداد_كونفيجوراتيون_فاليدات_سيتينج": "setoptconf.config.Configuration.validate_setting",
    "سيتوبتكونف_استثناء_اقرأ_فقط_خطأ": "setoptconf.exception.ReadOnlyError",
    "سيتوبتكونف_استثناء_بيانات_نوع_خطأ": "setoptconf.exception.DataTypeError",
    "سيتوبتكونف_استثناء_ضبط_وبت_كونف_خطأ": "setoptconf.exception.SetOptConfError",
    "سيتوبتكونف_استثناء_ميسينج_ريكويريد_خطأ": "setoptconf.exception.MissingRequiredError",
    "سيتوبتكونف_استثناء_نامينج_خطأ": "setoptconf.exception.NamingError",
    "سيتوبتكونف_داتاتيب_بولين": "setoptconf.datatype.Boolean",
    "سيتوبتكونف_داتاتيب_بولين_سانيتيز": "setoptconf.datatype.Boolean.sanitize",
    "سيتوبتكونف_داتاتيب_بيانات_نوع": "setoptconf.datatype.DataType",
    "سيتوبتكونف_داتاتيب_بيانات_نوع_سانيتيز": "setoptconf.datatype.DataType.sanitize",
    "سيتوبتكونف_داتاتيب_بيانات_نوع_هل_فاليد": "setoptconf.datatype.DataType.is_valid",
    "سيتوبتكونف_داتاتيب_تشويك": "setoptconf.datatype.Choice",
    "سيتوبتكونف_داتاتيب_تشويك_سانيتيز": "setoptconf.datatype.Choice.sanitize",
    "سيتوبتكونف_داتاتيب_عشري": "setoptconf.datatype.Float",
    "سيتوبتكونف_داتاتيب_عشري_سانيتيز": "setoptconf.datatype.Float.sanitize",
    "سيتوبتكونف_داتاتيب_قائمة": "setoptconf.datatype.List",
    "سيتوبتكونف_داتاتيب_قائمة_سانيتيز": "setoptconf.datatype.List.sanitize",
    "سيتوبتكونف_داتاتيب_نص": "setoptconf.datatype.String",
    "سيتوبتكونف_داتاتيب_نص_سانيتيز": "setoptconf.datatype.String.sanitize",
    "سيتوبتكونف_داتاتيب_ينتيجير": "setoptconf.datatype.Integer",
    "سيتوبتكونف_داتاتيب_ينتيجير_سانيتيز": "setoptconf.datatype.Integer.sanitize",
    "سيتوبتكونف_ساورك_أساس_ساورك": "setoptconf.source.base.Source",
    "سيتوبتكونف_ساورك_أساس_ساورك_جلب_إعداد": "setoptconf.source.base.Source.get_config",
    "سيتوبتكونف_ساورك_جسونفيل_جسون_ملف_ساورك": "setoptconf.source.jsonfile.JsonFileSource",
    "سيتوبتكونف_ساورك_جسونفيل_جسون_ملف_ساورك_جلب_سيتينجس_فروم_ملف": "setoptconf.source.jsonfile.JsonFileSource.get_settings_from_file",
    "سيتوبتكونف_ساورك_فيليباسيد_إعداد_ديريكتوري": "setoptconf.source.filebased.ConfigDirectory",
    "سيتوبتكونف_ساورك_فيليباسيد_ديريكتوري_موديفير": "setoptconf.source.filebased.DirectoryModifier",
    "سيتوبتكونف_ساورك_فيليباسيد_ملف_باسيد_ساورك": "setoptconf.source.filebased.FileBasedSource",
    "سيتوبتكونف_ساورك_فيليباسيد_ملف_باسيد_ساورك_جلب_إعداد": "setoptconf.source.filebased.FileBasedSource.get_config",
    "سيتوبتكونف_ساورك_فيليباسيد_ملف_باسيد_ساورك_جلب_سيتينجس_فروم_ملف": "setoptconf.source.filebased.FileBasedSource.get_settings_from_file",
    "سيتوبتكونف_ساورك_فيليباسيد_هوم_ديريكتوري": "setoptconf.source.filebased.HomeDirectory",
    "سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك": "setoptconf.source.commandline.CommandLineSource",
    "سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_بويلد_ارجومينت": "setoptconf.source.commandline.CommandLineSource.build_argument",
    "سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_بويلد_بارسير": "setoptconf.source.commandline.CommandLineSource.build_parser",
    "سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_جلب_أعلام": "setoptconf.source.commandline.CommandLineSource.get_flags",
    "سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_جلب_إعداد": "setoptconf.source.commandline.CommandLineSource.get_config",
    "سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_جلب_افتراضي": "setoptconf.source.commandline.CommandLineSource.get_default",
    "سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_جلب_اكتيون": "setoptconf.source.commandline.CommandLineSource.get_action",
    "سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_جلب_تشويسيس": "setoptconf.source.commandline.CommandLineSource.get_choices",
    "سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_جلب_ديست": "setoptconf.source.commandline.CommandLineSource.get_dest",
    "سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_جلب_ميتافار": "setoptconf.source.commandline.CommandLineSource.get_metavar",
    "سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_جلب_نوع": "setoptconf.source.commandline.CommandLineSource.get_type",
    "سيتوبتكونف_ساورك_كوماندلين_كوماند_سطر_ساورك_جلب_هيلب": "setoptconf.source.commandline.CommandLineSource.get_help",
    "سيتوبتكونف_ساورك_كونفيجفيل_إعداد_ملف_ساورك": "setoptconf.source.configfile.ConfigFileSource",
    "سيتوبتكونف_ساورك_كونفيجفيل_إعداد_ملف_ساورك_جلب_سيتينجس_فروم_ملف": "setoptconf.source.configfile.ConfigFileSource.get_settings_from_file",
    "سيتوبتكونف_ساورك_مابينج_مابينج_ساورك": "setoptconf.source.mapping.MappingSource",
    "سيتوبتكونف_ساورك_مابينج_مابينج_ساورك_جلب_إعداد": "setoptconf.source.mapping.MappingSource.get_config",
    "سيتوبتكونف_ساورك_مودوبج_مودول_ساورك": "setoptconf.source.modobj.ModuleSource",
    "سيتوبتكونف_ساورك_مودوبج_مودول_ساورك_جلب_إعداد": "setoptconf.source.modobj.ModuleSource.get_config",
    "سيتوبتكونف_ساورك_مودوبج_وبجيكت_ساورك": "setoptconf.source.modobj.ObjectSource",
    "سيتوبتكونف_ساورك_مودوبج_وبجيكت_ساورك_جلب_إعداد": "setoptconf.source.modobj.ObjectSource.get_config",
    "سيتوبتكونف_ساورك_ياملفيل_يامل_ملف_ساورك": "setoptconf.source.yamlfile.YamlFileSource",
    "سيتوبتكونف_ساورك_ياملفيل_يامل_ملف_ساورك_جلب_سيتينجس_فروم_ملف": "setoptconf.source.yamlfile.YamlFileSource.get_settings_from_file",
    "سيتوبتكونف_ساورك_ينفيرونمينت_ينفيرونمينت_فاريابل_ساورك": "setoptconf.source.environment.EnvironmentVariableSource",
    "سيتوبتكونف_ساورك_ينفيرونمينت_ينفيرونمينت_فاريابل_ساورك_جلب_إعداد": "setoptconf.source.environment.EnvironmentVariableSource.get_config",
    "سيتوبتكونف_ساورك_ينفيرونمينت_ينفيرونمينت_فاريابل_ساورك_جلب_سيتينج": "setoptconf.source.environment.EnvironmentVariableSource.get_setting",
    "سيتوبتكونف_سيتينج_بولين_سيتينج": "setoptconf.setting.BooleanSetting",
    "سيتوبتكونف_سيتينج_تشويك_سيتينج": "setoptconf.setting.ChoiceSetting",
    "سيتوبتكونف_سيتينج_سيتينج": "setoptconf.setting.Setting",
    "سيتوبتكونف_سيتينج_عشري_سيتينج": "setoptconf.setting.FloatSetting",
    "سيتوبتكونف_سيتينج_قائمة_سيتينج": "setoptconf.setting.ListSetting",
    "سيتوبتكونف_سيتينج_نص_سيتينج": "setoptconf.setting.StringSetting",
    "سيتوبتكونف_سيتينج_ينتيجير_سيتينج": "setoptconf.setting.IntegerSetting",
    "سيتوبتكونف_ماناجير_كونفيجوراتيون_ماناجير": "setoptconf.manager.ConfigurationManager",
    "سيتوبتكونف_ماناجير_كونفيجوراتيون_ماناجير_أضف": "setoptconf.manager.ConfigurationManager.add",
    "سيتوبتكونف_ماناجير_كونفيجوراتيون_ماناجير_ريتريف": "setoptconf.manager.ConfigurationManager.retrieve",
    "سيتوبتكونف_وتيل_كسف_إلى_قائمة": "setoptconf.util.csv_to_list",
}

SETOPTCONF_TMP_CONSTS = {
}

IMPORT_MODULES = ['setoptconf', 'setoptconf.config', 'setoptconf.datatype', 'setoptconf.exception', 'setoptconf.manager', 'setoptconf.setting', 'setoptconf.source.base', 'setoptconf.source.commandline', 'setoptconf.source.configfile', 'setoptconf.source.environment', 'setoptconf.source.filebased', 'setoptconf.source.jsonfile', 'setoptconf.source.mapping', 'setoptconf.source.modobj', 'setoptconf.source.yamlfile', 'setoptconf.util']
IMPORT_CHECK = r"(?<![\w.])(?:setoptconf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SETOPTCONF_TMP_HELP = [
    "# setoptconf_tmp - مكتبة setoptconf للغة APL",
]

_SETOPTCONF_TMP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _setoptconf_tmp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SETOPTCONF_TMP_CONSTS:
        return SETOPTCONF_TMP_CONSTS[word]
    if word in SETOPTCONF_TMP_FUNCS:
        return SETOPTCONF_TMP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SETOPTCONF_TMP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SETOPTCONF_TMP_TOKEN.sub(_setoptconf_tmp_replace, text)

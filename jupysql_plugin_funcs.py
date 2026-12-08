"""مولّد تلقائياً — مكتبة jupysql_plugin لـ APL.

مكتبة jupysql_plugin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupysql_plugin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYSQL_PLUGIN_FUNCS = {
    "جوبيسقل_بلوجين_ويدجيتس_كونيكتور_ويدجيت_كونيكتور_ويدجيت": "jupysql_plugin.widgets.connector_widget.ConnectorWidget",
    "جوبيسقل_بلوجين_ويدجيتس_كونيكتور_ويدجيت_كونيكتور_ويدجيت_سيند_خطأ_ميساج_إلى_فرونتيند": "jupysql_plugin.widgets.connector_widget.ConnectorWidget.send_error_message_to_frontend",
    "جوبيسقل_بلوجين_ويدجيتس_كونيكتيونس_كونيكتور_ويدجيت_ماناجير": "jupysql_plugin.widgets.connections.ConnectorWidgetManager",
    "جوبيسقل_بلوجين_ويدجيتس_كونيكتيونس_كونيكتور_ويدجيت_ماناجير_احذف_سيكتيون_ويث_اسم": "jupysql_plugin.widgets.connections.ConnectorWidgetManager.delete_section_with_name",
    "جوبيسقل_بلوجين_ويدجيتس_كونيكتيونس_كونيكتور_ويدجيت_ماناجير_جلب_كونيكتيونس_فروم_إعداد_ملف": "jupysql_plugin.widgets.connections.ConnectorWidgetManager.get_connections_from_config_file",
    "جوبيسقل_بلوجين_ويدجيتس_كونيكتيونس_كونيكتور_ويدجيت_ماناجير_جلب_مسار_إلى_إعداد_ملف": "jupysql_plugin.widgets.connections.ConnectorWidgetManager.get_path_to_config_file",
    "جوبيسقل_بلوجين_ويدجيتس_كونيكتيونس_كونيكتور_ويدجيت_ماناجير_ساف_كونيكتيون_إلى_إعداد_ملف_اند_كونيكت": "jupysql_plugin.widgets.connections.ConnectorWidgetManager.save_connection_to_config_file_and_connect",
    "جوبيسقل_بلوجين_ويدجيتس_كونيكتيونس_كونيكتور_ويدجيت_ماناجير_سيكتيون_اسم_الريدي_يكسيستس": "jupysql_plugin.widgets.connections.ConnectorWidgetManager.section_name_already_exists",
    "جوبيسقل_بلوجين_ويدجيتس_كونيكتيونس_كونيكتور_ويدجيت_ماناجير_كونيكت_إلى_داتاباس": "jupysql_plugin.widgets.connections.ConnectorWidgetManager.connect_to_database",
    "جوبيسقل_بلوجين_ويدجيتس_كونيكتيونس_كونيكتور_ويدجيت_ماناجير_كونيكت_إلى_داتاباس_ين_سيكتيون": "jupysql_plugin.widgets.connections.ConnectorWidgetManager.connect_to_database_in_section",
    "جوبيسقل_بلوجين_ويدجيتس_كونيكتيونس_كونيكتور_ويدجيت_ماناجير_هل_إعداد_يكسيست": "jupysql_plugin.widgets.connections.ConnectorWidgetManager.is_config_exist",
    "جوبيسقل_بلوجين_يكسيبتيونس_كونيكتيون_ويث_اسم_الريدي_يكسيستس": "jupysql_plugin.exceptions.ConnectionWithNameAlreadyExists",
}

JUPYSQL_PLUGIN_CONSTS = {
}

IMPORT_MODULES = ['jupysql_plugin', 'jupysql_plugin.exceptions', 'jupysql_plugin.widgets.connections', 'jupysql_plugin.widgets.connector_widget']
IMPORT_CHECK = r"(?<![\w.])(?:jupysql_plugin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYSQL_PLUGIN_HELP = [
    "# jupysql_plugin - مكتبة jupysql_plugin للغة APL",
]

_JUPYSQL_PLUGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupysql_plugin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYSQL_PLUGIN_CONSTS:
        return JUPYSQL_PLUGIN_CONSTS[word]
    if word in JUPYSQL_PLUGIN_FUNCS:
        return JUPYSQL_PLUGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYSQL_PLUGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYSQL_PLUGIN_TOKEN.sub(_jupysql_plugin_replace, text)

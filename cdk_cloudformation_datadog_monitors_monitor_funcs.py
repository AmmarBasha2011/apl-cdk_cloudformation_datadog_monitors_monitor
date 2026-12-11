"""مولّد تلقائياً — مكتبة cdk_cloudformation_datadog_monitors_monitor لـ APL.

مكتبة cdk_cloudformation_datadog_monitors_monitor للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cdk_cloudformation_datadog_monitors_monitor، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CDK_CLOUDFORMATION_DATADOG_MONITORS_MONITOR_FUNCS = {
    "كدك_كلاودفورماتيون_داتادوج_مونيتورس_مونيتور_كريتور": "cdk_cloudformation_datadog_monitors_monitor.Creator",
    "كدك_كلاودفورماتيون_داتادوج_مونيتورس_مونيتور_كفن_مونيتور": "cdk_cloudformation_datadog_monitors_monitor.CfnMonitor",
    "كدك_كلاودفورماتيون_داتادوج_مونيتورس_مونيتور_كفن_مونيتور_بروبس": "cdk_cloudformation_datadog_monitors_monitor.CfnMonitorProps",
    "كدك_كلاودفورماتيون_داتادوج_مونيتورس_مونيتور_كفن_مونيتور_بروبس_نوع": "cdk_cloudformation_datadog_monitors_monitor.CfnMonitorPropsType",
    "كدك_كلاودفورماتيون_داتادوج_مونيتورس_مونيتور_كلاودفورماتيون_خيارات": "cdk_cloudformation_datadog_monitors_monitor.CloudformationOptions",
    "كدك_كلاودفورماتيون_داتادوج_مونيتورس_مونيتور_مونيتور_اسيت": "cdk_cloudformation_datadog_monitors_monitor.MonitorAsset",
    "كدك_كلاودفورماتيون_داتادوج_مونيتورس_مونيتور_مونيتور_اسيت_ريساورك_نوع": "cdk_cloudformation_datadog_monitors_monitor.MonitorAssetResourceType",
    "كدك_كلاودفورماتيون_داتادوج_مونيتورس_مونيتور_مونيتور_اسيت_كاتيجوري": "cdk_cloudformation_datadog_monitors_monitor.MonitorAssetCategory",
    "كدك_كلاودفورماتيون_داتادوج_مونيتورس_مونيتور_مونيتور_ثريشولد_نوافذ": "cdk_cloudformation_datadog_monitors_monitor.MonitorThresholdWindows",
    "كدك_كلاودفورماتيون_داتادوج_مونيتورس_مونيتور_مونيتور_ثريشولدس": "cdk_cloudformation_datadog_monitors_monitor.MonitorThresholds",
    "كدك_كلاودفورماتيون_داتادوج_مونيتورس_مونيتور_مونيتور_خيارات": "cdk_cloudformation_datadog_monitors_monitor.MonitorOptions",
    "كدك_كلاودفورماتيون_داتادوج_مونيتورس_مونيتور_مونيتور_خيارات_رينوتيفي_ستاتوسيس": "cdk_cloudformation_datadog_monitors_monitor.MonitorOptionsRenotifyStatuses",
    "كدك_كلاودفورماتيون_داتادوج_مونيتورس_مونيتور_مونيتور_ستشيدولينج_خيارات": "cdk_cloudformation_datadog_monitors_monitor.MonitorSchedulingOptions",
    "كدك_كلاودفورماتيون_داتادوج_مونيتورس_مونيتور_مونيتور_ستشيدولينج_خيارات_يفالواتيون_نافذة": "cdk_cloudformation_datadog_monitors_monitor.MonitorSchedulingOptionsEvaluationWindow",
    "كدك_كلاودفورماتيون_داتادوج_مونيتورس_مونيتور_مونيتور_عند_ميسينج_بيانات": "cdk_cloudformation_datadog_monitors_monitor.MonitorOnMissingData",
    "كدك_كلاودفورماتيون_داتادوج_مونيتورس_مونيتور_مونيتور_نوتيفيكاتيون_بريسيت_اسم": "cdk_cloudformation_datadog_monitors_monitor.MonitorNotificationPresetName",
}

CDK_CLOUDFORMATION_DATADOG_MONITORS_MONITOR_CONSTS = {
}

IMPORT_MODULES = ['cdk_cloudformation_datadog_monitors_monitor']
IMPORT_CHECK = r"(?<![\w.])(?:cdk_cloudformation_datadog_monitors_monitor)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CDK_CLOUDFORMATION_DATADOG_MONITORS_MONITOR_HELP = [
    "# cdk_cloudformation_datadog_monitors_monitor - مكتبة cdk_cloudformation_datadog_monitors_monitor للغة APL",
]

_CDK_CLOUDFORMATION_DATADOG_MONITORS_MONITOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cdk_cloudformation_datadog_monitors_monitor_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CDK_CLOUDFORMATION_DATADOG_MONITORS_MONITOR_CONSTS:
        return CDK_CLOUDFORMATION_DATADOG_MONITORS_MONITOR_CONSTS[word]
    if word in CDK_CLOUDFORMATION_DATADOG_MONITORS_MONITOR_FUNCS:
        return CDK_CLOUDFORMATION_DATADOG_MONITORS_MONITOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CDK_CLOUDFORMATION_DATADOG_MONITORS_MONITOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CDK_CLOUDFORMATION_DATADOG_MONITORS_MONITOR_TOKEN.sub(_cdk_cloudformation_datadog_monitors_monitor_replace, text)

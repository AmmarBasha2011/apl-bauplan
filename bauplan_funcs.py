"""مولّد تلقائياً — مكتبة bauplan لـ APL.

مكتبة bauplan للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bauplan، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BAUPLAN_FUNCS = {
    "باوبلان_حالة_تابل_إنشاء_بلان_ابلي_حالة": "bauplan.state.TableCreatePlanApplyState",
    "باوبلان_حالة_تابل_إنشاء_بلان_حالة": "bauplan.state.TableCreatePlanState",
    "باوبلان_حالة_تابل_إنشاء_بلان_كونتيكست": "bauplan.state.TableCreatePlanContext",
    "باوبلان_حالة_تابل_بيانات_يمبورت_حالة": "bauplan.state.TableDataImportState",
    "باوبلان_حالة_تابل_بيانات_يمبورت_كونتيكست": "bauplan.state.TableDataImportContext",
    "باوبلان_حالة_شغّل_حالة": "bauplan.state.RunState",
    "باوبلان_حالة_شغّل_يكسيكوتيون_كونتيكست": "bauplan.state.RunExecutionContext",
    "باوبلان_حالة_يكستيرنال_تابل_إنشاء_حالة": "bauplan.state.ExternalTableCreateState",
    "باوبلان_حالة_يكستيرنال_تابل_إنشاء_كونتيكست": "bauplan.state.ExternalTableCreateContext",
    "باوبلان_رونير_نود_معلومات": "bauplan.RunnerNodeInfo",
    "باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_اكسيبتيد_قيم": "bauplan.standard_expectations.expect_column_accepted_values",
    "باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_سوم_نول": "bauplan.standard_expectations.expect_column_some_null",
    "باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_كل_فريد": "bauplan.standard_expectations.expect_column_all_unique",
    "باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_كل_نول": "bauplan.standard_expectations.expect_column_all_null",
    "باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_متوسط_جريتير_ثان": "bauplan.standard_expectations.expect_column_mean_greater_than",
    "باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_متوسط_جريتير_ور_يكوال_ثان": "bauplan.standard_expectations.expect_column_mean_greater_or_equal_than",
    "باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_متوسط_سمالير_ثان": "bauplan.standard_expectations.expect_column_mean_smaller_than",
    "باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_متوسط_سمالير_ور_يكوال_ثان": "bauplan.standard_expectations.expect_column_mean_smaller_or_equal_than",
    "باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_نو_نولس": "bauplan.standard_expectations.expect_column_no_nulls",
    "باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_نوت_فريد": "bauplan.standard_expectations.expect_column_not_unique",
    "باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_يكوال_كونكاتيناتيون": "bauplan.standard_expectations.expect_column_equal_concatenation",
    "باوبلان_ستشيما_DAG_نود": "bauplan.schema.DAGNode",
    "باوبلان_ستشيما_DAG_يدج": "bauplan.schema.DAGEdge",
    "باوبلان_ستشيما_اكتور": "bauplan.schema.Actor",
    "باوبلان_ستشيما_برانتش": "bauplan.schema.Branch",
    "باوبلان_ستشيما_تابل": "bauplan.schema.Table",
    "باوبلان_ستشيما_تابل_فيلد": "bauplan.schema.TableField",
    "باوبلان_ستشيما_تابل_كيند": "bauplan.schema.TableKind",
    "باوبلان_ستشيما_تابل_هل_ماناجيد": "bauplan.schema.Table.is_managed",
    "باوبلان_ستشيما_تابل_هل_يكستيرنال": "bauplan.schema.Table.is_external",
    "باوبلان_ستشيما_تاج": "bauplan.schema.Tag",
    "باوبلان_ستشيما_جوب": "bauplan.schema.Job",
    "باوبلان_ستشيما_جوب_حالة": "bauplan.schema.JobState",
    "باوبلان_ستشيما_جوب_سجل_تدفق": "bauplan.schema.JobLogStream",
    "باوبلان_ستشيما_جوب_سجل_ليفيل": "bauplan.schema.JobLogLevel",
    "باوبلان_ستشيما_جوب_سجل_يفينت": "bauplan.schema.JobLogEvent",
    "باوبلان_ستشيما_جوب_كونتيكست": "bauplan.schema.JobContext",
    "باوبلان_ستشيما_جوب_كيند": "bauplan.schema.JobKind",
    "باوبلان_ستشيما_ديتاتشيد_ريف": "bauplan.schema.DetachedRef",
    "باوبلان_ستشيما_ريف": "bauplan.schema.Ref",
    "باوبلان_ستشيما_ريف_نوع": "bauplan.schema.RefType",
    "باوبلان_ستشيما_قسّم_فيلد": "bauplan.schema.PartitionField",
    "باوبلان_ستشيما_كوميت": "bauplan.schema.Commit",
    "باوبلان_ستشيما_ناميسباك": "bauplan.schema.Namespace",
    "باوبلان_كلينت": "bauplan.Client",
    "باوبلان_كلينت_إنشاء_برانتش": "bauplan.Client.create_branch",
    "باوبلان_كلينت_إنشاء_تابل": "bauplan.Client.create_table",
    "باوبلان_كلينت_إنشاء_تاج": "bauplan.Client.create_tag",
    "باوبلان_كلينت_إنشاء_ناميسباك": "bauplan.Client.create_namespace",
    "باوبلان_كلينت_إنشاء_يكستيرنال_تابل_فروم_باركويت": "bauplan.Client.create_external_table_from_parquet",
    "باوبلان_كلينت_إنشاء_يكستيرنال_تابل_فروم_ميتاداتا": "bauplan.Client.create_external_table_from_metadata",
    "باوبلان_كلينت_ابلي_تابل_كريتيون_بلان": "bauplan.Client.apply_table_creation_plan",
    "باوبلان_كلينت_احذف_برانتش": "bauplan.Client.delete_branch",
    "باوبلان_كلينت_احذف_تابل": "bauplan.Client.delete_table",
    "باوبلان_كلينت_احذف_تاج": "bauplan.Client.delete_tag",
    "باوبلان_كلينت_احذف_ناميسباك": "bauplan.Client.delete_namespace",
    "باوبلان_كلينت_بلان_تابل_كريتيون": "bauplan.Client.plan_table_creation",
    "باوبلان_كلينت_جلب_برانتش": "bauplan.Client.get_branch",
    "باوبلان_كلينت_جلب_برانتشيس": "bauplan.Client.get_branches",
    "باوبلان_كلينت_جلب_تابل": "bauplan.Client.get_table",
    "باوبلان_كلينت_جلب_تابليس": "bauplan.Client.get_tables",
    "باوبلان_كلينت_جلب_تاج": "bauplan.Client.get_tag",
    "باوبلان_كلينت_جلب_تاجس": "bauplan.Client.get_tags",
    "باوبلان_كلينت_جلب_جوب": "bauplan.Client.get_job",
    "باوبلان_كلينت_جلب_جوب_كونتيكست": "bauplan.Client.get_job_context",
    "باوبلان_كلينت_جلب_جوب_كونتيكستس": "bauplan.Client.get_job_contexts",
    "باوبلان_كلينت_جلب_جوب_لوجس": "bauplan.Client.get_job_logs",
    "باوبلان_كلينت_جلب_جوبس": "bauplan.Client.get_jobs",
    "باوبلان_كلينت_جلب_كوميتس": "bauplan.Client.get_commits",
    "باوبلان_كلينت_جلب_ناميسباسيس": "bauplan.Client.get_namespaces",
    "باوبلان_كلينت_جلب_ناميسباك": "bauplan.Client.get_namespace",
    "باوبلان_كلينت_ريفيرت_تابل": "bauplan.Client.revert_table",
    "باوبلان_كلينت_رينام_برانتش": "bauplan.Client.rename_branch",
    "باوبلان_كلينت_رينام_تاج": "bauplan.Client.rename_tag",
    "باوبلان_كلينت_سكان": "bauplan.Client.scan",
    "باوبلان_كلينت_شغّل": "bauplan.Client.run",
    "باوبلان_كلينت_كانسيل_جوب": "bauplan.Client.cancel_job",
    "باوبلان_كلينت_كويري": "bauplan.Client.query",
    "باوبلان_كلينت_كويري_إلى_باركويت_ملف": "bauplan.Client.query_to_parquet_file",
    "باوبلان_كلينت_كويري_إلى_جسون_ملف": "bauplan.Client.query_to_json_file",
    "باوبلان_كلينت_كويري_إلى_جينيراتور": "bauplan.Client.query_to_generator",
    "باوبلان_كلينت_كويري_إلى_كسف_ملف": "bauplan.Client.query_to_csv_file",
    "باوبلان_كلينت_معلومات": "bauplan.Client.info",
    "باوبلان_كلينت_ميرج_برانتش": "bauplan.Client.merge_branch",
    "باوبلان_كلينت_يمبورت_بيانات": "bauplan.Client.import_data",
    "باوبلان_كلينت_يملك_برانتش": "bauplan.Client.has_branch",
    "باوبلان_كلينت_يملك_تابل": "bauplan.Client.has_table",
    "باوبلان_كلينت_يملك_تاج": "bauplan.Client.has_tag",
    "باوبلان_كلينت_يملك_ناميسباك": "bauplan.Client.has_namespace",
    "باوبلان_معلومات_حالة": "bauplan.InfoState",
    "باوبلان_ورجانيزاتيون_معلومات": "bauplan.OrganizationInfo",
    "باوبلان_وسير_معلومات": "bauplan.UserInfo",
}

BAUPLAN_CONSTS = {
}

IMPORT_MODULES = ['bauplan', 'bauplan.schema', 'bauplan.standard_expectations', 'bauplan.state']
IMPORT_CHECK = r"(?<![\w.])(?:bauplan)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BAUPLAN_HELP = [
    "# bauplan - مكتبة bauplan للغة APL",
]

_BAUPLAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _bauplan_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BAUPLAN_CONSTS:
        return BAUPLAN_CONSTS[word]
    if word in BAUPLAN_FUNCS:
        return BAUPLAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BAUPLAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BAUPLAN_TOKEN.sub(_bauplan_replace, text)

Last updated: 2026-12-06

# مكتبة bauplan للغة APL

مكتبة bauplan للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bauplan`.

## التثبيت

```
عمار مكتبة تحميل bauplan
```

أو من داخل مشروعك:

```apl
استورد bauplan
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bauplan`، فلازم تكون متسطبة:

```
pip install bauplan
```

## الكلمات اللي بتضيفها

**92 عنصراً عربياً** (الدوال: 92، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باوبلان_حالة_تابل_إنشاء_بلان_ابلي_حالة` | `bauplan.state.TableCreatePlanApplyState` | دالة |
| `باوبلان_حالة_تابل_إنشاء_بلان_حالة` | `bauplan.state.TableCreatePlanState` | دالة |
| `باوبلان_حالة_تابل_إنشاء_بلان_كونتيكست` | `bauplan.state.TableCreatePlanContext` | دالة |
| `باوبلان_حالة_تابل_بيانات_يمبورت_حالة` | `bauplan.state.TableDataImportState` | دالة |
| `باوبلان_حالة_تابل_بيانات_يمبورت_كونتيكست` | `bauplan.state.TableDataImportContext` | دالة |
| `باوبلان_حالة_شغّل_حالة` | `bauplan.state.RunState` | دالة |
| `باوبلان_حالة_شغّل_يكسيكوتيون_كونتيكست` | `bauplan.state.RunExecutionContext` | دالة |
| `باوبلان_حالة_يكستيرنال_تابل_إنشاء_حالة` | `bauplan.state.ExternalTableCreateState` | دالة |
| `باوبلان_حالة_يكستيرنال_تابل_إنشاء_كونتيكست` | `bauplan.state.ExternalTableCreateContext` | دالة |
| `باوبلان_رونير_نود_معلومات` | `bauplan.RunnerNodeInfo` | دالة |
| `باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_اكسيبتيد_قيم` | `bauplan.standard_expectations.expect_column_accepted_values` | دالة |
| `باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_سوم_نول` | `bauplan.standard_expectations.expect_column_some_null` | دالة |
| `باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_كل_فريد` | `bauplan.standard_expectations.expect_column_all_unique` | دالة |
| `باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_كل_نول` | `bauplan.standard_expectations.expect_column_all_null` | دالة |
| `باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_متوسط_جريتير_ثان` | `bauplan.standard_expectations.expect_column_mean_greater_than` | دالة |
| `باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_متوسط_جريتير_ور_يكوال_ثان` | `bauplan.standard_expectations.expect_column_mean_greater_or_equal_than` | دالة |
| `باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_متوسط_سمالير_ثان` | `bauplan.standard_expectations.expect_column_mean_smaller_than` | دالة |
| `باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_متوسط_سمالير_ور_يكوال_ثان` | `bauplan.standard_expectations.expect_column_mean_smaller_or_equal_than` | دالة |
| `باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_نو_نولس` | `bauplan.standard_expectations.expect_column_no_nulls` | دالة |
| `باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_نوت_فريد` | `bauplan.standard_expectations.expect_column_not_unique` | دالة |
| `باوبلان_ستاندارد_يكسبيكتاتيونس_يكسبيكت_كولومن_يكوال_كونكاتيناتيون` | `bauplan.standard_expectations.expect_column_equal_concatenation` | دالة |
| `باوبلان_ستشيما_DAG_نود` | `bauplan.schema.DAGNode` | دالة |
| `باوبلان_ستشيما_DAG_يدج` | `bauplan.schema.DAGEdge` | دالة |
| `باوبلان_ستشيما_اكتور` | `bauplan.schema.Actor` | دالة |
| `باوبلان_ستشيما_برانتش` | `bauplan.schema.Branch` | دالة |
| `باوبلان_ستشيما_تابل` | `bauplan.schema.Table` | دالة |
| `باوبلان_ستشيما_تابل_فيلد` | `bauplan.schema.TableField` | دالة |
| `باوبلان_ستشيما_تابل_كيند` | `bauplan.schema.TableKind` | دالة |
| `باوبلان_ستشيما_تابل_هل_ماناجيد` | `bauplan.schema.Table.is_managed` | دالة |
| `باوبلان_ستشيما_تابل_هل_يكستيرنال` | `bauplan.schema.Table.is_external` | دالة |
| `باوبلان_ستشيما_تاج` | `bauplan.schema.Tag` | دالة |
| `باوبلان_ستشيما_جوب` | `bauplan.schema.Job` | دالة |
| `باوبلان_ستشيما_جوب_حالة` | `bauplan.schema.JobState` | دالة |
| `باوبلان_ستشيما_جوب_سجل_تدفق` | `bauplan.schema.JobLogStream` | دالة |
| `باوبلان_ستشيما_جوب_سجل_ليفيل` | `bauplan.schema.JobLogLevel` | دالة |
| `باوبلان_ستشيما_جوب_سجل_يفينت` | `bauplan.schema.JobLogEvent` | دالة |
| `باوبلان_ستشيما_جوب_كونتيكست` | `bauplan.schema.JobContext` | دالة |
| `باوبلان_ستشيما_جوب_كيند` | `bauplan.schema.JobKind` | دالة |
| `باوبلان_ستشيما_ديتاتشيد_ريف` | `bauplan.schema.DetachedRef` | دالة |
| `باوبلان_ستشيما_ريف` | `bauplan.schema.Ref` | دالة |
| `باوبلان_ستشيما_ريف_نوع` | `bauplan.schema.RefType` | دالة |
| `باوبلان_ستشيما_قسّم_فيلد` | `bauplan.schema.PartitionField` | دالة |
| `باوبلان_ستشيما_كوميت` | `bauplan.schema.Commit` | دالة |
| `باوبلان_ستشيما_ناميسباك` | `bauplan.schema.Namespace` | دالة |
| `باوبلان_كلينت` | `bauplan.Client` | دالة |
| `باوبلان_كلينت_إنشاء_برانتش` | `bauplan.Client.create_branch` | دالة |
| `باوبلان_كلينت_إنشاء_تابل` | `bauplan.Client.create_table` | دالة |
| `باوبلان_كلينت_إنشاء_تاج` | `bauplan.Client.create_tag` | دالة |
| `باوبلان_كلينت_إنشاء_ناميسباك` | `bauplan.Client.create_namespace` | دالة |
| `باوبلان_كلينت_إنشاء_يكستيرنال_تابل_فروم_باركويت` | `bauplan.Client.create_external_table_from_parquet` | دالة |
| `باوبلان_كلينت_إنشاء_يكستيرنال_تابل_فروم_ميتاداتا` | `bauplan.Client.create_external_table_from_metadata` | دالة |
| `باوبلان_كلينت_ابلي_تابل_كريتيون_بلان` | `bauplan.Client.apply_table_creation_plan` | دالة |
| `باوبلان_كلينت_احذف_برانتش` | `bauplan.Client.delete_branch` | دالة |
| `باوبلان_كلينت_احذف_تابل` | `bauplan.Client.delete_table` | دالة |
| `باوبلان_كلينت_احذف_تاج` | `bauplan.Client.delete_tag` | دالة |
| `باوبلان_كلينت_احذف_ناميسباك` | `bauplan.Client.delete_namespace` | دالة |
| `باوبلان_كلينت_بلان_تابل_كريتيون` | `bauplan.Client.plan_table_creation` | دالة |
| `باوبلان_كلينت_جلب_برانتش` | `bauplan.Client.get_branch` | دالة |
| `باوبلان_كلينت_جلب_برانتشيس` | `bauplan.Client.get_branches` | دالة |
| `باوبلان_كلينت_جلب_تابل` | `bauplan.Client.get_table` | دالة |
| `باوبلان_كلينت_جلب_تابليس` | `bauplan.Client.get_tables` | دالة |
| `باوبلان_كلينت_جلب_تاج` | `bauplan.Client.get_tag` | دالة |
| `باوبلان_كلينت_جلب_تاجس` | `bauplan.Client.get_tags` | دالة |
| `باوبلان_كلينت_جلب_جوب` | `bauplan.Client.get_job` | دالة |
| `باوبلان_كلينت_جلب_جوب_كونتيكست` | `bauplan.Client.get_job_context` | دالة |
| `باوبلان_كلينت_جلب_جوب_كونتيكستس` | `bauplan.Client.get_job_contexts` | دالة |
| `باوبلان_كلينت_جلب_جوب_لوجس` | `bauplan.Client.get_job_logs` | دالة |
| `باوبلان_كلينت_جلب_جوبس` | `bauplan.Client.get_jobs` | دالة |
| `باوبلان_كلينت_جلب_كوميتس` | `bauplan.Client.get_commits` | دالة |
| `باوبلان_كلينت_جلب_ناميسباسيس` | `bauplan.Client.get_namespaces` | دالة |
| `باوبلان_كلينت_جلب_ناميسباك` | `bauplan.Client.get_namespace` | دالة |
| `باوبلان_كلينت_ريفيرت_تابل` | `bauplan.Client.revert_table` | دالة |
| `باوبلان_كلينت_رينام_برانتش` | `bauplan.Client.rename_branch` | دالة |
| `باوبلان_كلينت_رينام_تاج` | `bauplan.Client.rename_tag` | دالة |
| `باوبلان_كلينت_سكان` | `bauplan.Client.scan` | دالة |
| `باوبلان_كلينت_شغّل` | `bauplan.Client.run` | دالة |
| `باوبلان_كلينت_كانسيل_جوب` | `bauplan.Client.cancel_job` | دالة |
| `باوبلان_كلينت_كويري` | `bauplan.Client.query` | دالة |
| `باوبلان_كلينت_كويري_إلى_باركويت_ملف` | `bauplan.Client.query_to_parquet_file` | دالة |
| `باوبلان_كلينت_كويري_إلى_جسون_ملف` | `bauplan.Client.query_to_json_file` | دالة |
| `باوبلان_كلينت_كويري_إلى_جينيراتور` | `bauplan.Client.query_to_generator` | دالة |
| `باوبلان_كلينت_كويري_إلى_كسف_ملف` | `bauplan.Client.query_to_csv_file` | دالة |
| `باوبلان_كلينت_معلومات` | `bauplan.Client.info` | دالة |
| `باوبلان_كلينت_ميرج_برانتش` | `bauplan.Client.merge_branch` | دالة |
| `باوبلان_كلينت_يمبورت_بيانات` | `bauplan.Client.import_data` | دالة |
| `باوبلان_كلينت_يملك_برانتش` | `bauplan.Client.has_branch` | دالة |
| `باوبلان_كلينت_يملك_تابل` | `bauplan.Client.has_table` | دالة |
| `باوبلان_كلينت_يملك_تاج` | `bauplan.Client.has_tag` | دالة |
| `باوبلان_كلينت_يملك_ناميسباك` | `bauplan.Client.has_namespace` | دالة |
| `باوبلان_معلومات_حالة` | `bauplan.InfoState` | دالة |
| `باوبلان_ورجانيزاتيون_معلومات` | `bauplan.OrganizationInfo` | دالة |
| `باوبلان_وسير_معلومات` | `bauplan.UserInfo` | دالة |

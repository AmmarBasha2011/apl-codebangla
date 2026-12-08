# مكتبة codebangla للغة APL

مكتبة codebangla للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `codebangla`.

## التثبيت

```
عمار مكتبة تحميل codebangla
```

أو من داخل مشروعك:

```apl
استورد codebangla
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `codebangla`، فلازم تكون متسطبة:

```
pip install codebangla
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 60، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوديبانجلا_ترانسبيلير_ادفانسيد_ترانسبيلير` | `codebangla.transpiler.AdvancedTranspiler` | دالة |
| `كوديبانجلا_ترانسبيلير_ادفانسيد_ترانسبيلير_ترانسبيل` | `codebangla.transpiler.AdvancedTranspiler.transpile` | دالة |
| `كوديبانجلا_ترانسبيلير_بانجلا_AST_ترانسفورمير` | `codebangla.transpiler.BanglaASTTransformer` | دالة |
| `كوديبانجلا_ترانسبيلير_بانجلا_AST_ترانسفورمير_فيسيت_فونكتيون_ديف` | `codebangla.transpiler.BanglaASTTransformer.visit_FunctionDef` | دالة |
| `كوديبانجلا_ترانسبيلير_بانجلا_AST_ترانسفورمير_فيسيت_كلاس_ديف` | `codebangla.transpiler.BanglaASTTransformer.visit_ClassDef` | دالة |
| `كوديبانجلا_ترانسبيلير_ترانسبيل` | `codebangla.transpiler.transpile` | دالة |
| `كوديبانجلا_ترانسبيلير_ترانسبيلاتيون_نتيجة` | `codebangla.transpiler.TranspilationResult` | دالة |
| `كوديبانجلا_ترانسبيلير_ترانسبيلير_إعداد` | `codebangla.transpiler.TranspilerConfig` | دالة |
| `كوديبانجلا_ترانسبيلير_ترانسبيلير_خطأ` | `codebangla.transpiler.TranspilerError` | دالة |
| `كوديبانجلا_ترانسبيلير_ترانسبيلير_خطأ_فورمات_ميساج` | `codebangla.transpiler.TranspilerError.format_message` | دالة |
| `كوديبانجلا_ترانسبيلير_سيمانتيك_ترانسبيلير_خطأ` | `codebangla.transpiler.SemanticTranspilerError` | دالة |
| `كوديبانجلا_ترانسبيلير_سينتاكس_ترانسبيلير_خطأ` | `codebangla.transpiler.SyntaxTranspilerError` | دالة |
| `كوديبانجلا_توكينيزير_إنشاء_توكينيزير` | `codebangla.tokenizer.create_tokenizer` | دالة |
| `كوديبانجلا_توكينيزير_ادفانسيد_توكينيزير` | `codebangla.tokenizer.AdvancedTokenizer` | دالة |
| `كوديبانجلا_توكينيزير_ادفانسيد_توكينيزير_توكينيز` | `codebangla.tokenizer.AdvancedTokenizer.tokenize` | دالة |
| `كوديبانجلا_توكينيزير_توكين_نوع` | `codebangla.tokenizer.TokenType` | دالة |
| `كوديبانجلا_توكينيزير_توكينيزاتيون_خطأ` | `codebangla.tokenizer.TokenizationError` | دالة |
| `كوديبانجلا_توكينيزير_كود_بانجلا_توكين` | `codebangla.tokenizer.CodeBanglaToken` | دالة |
| `كوديبانجلا_كلي_جلب_تيمبلات_كونتينت` | `codebangla.cli.get_template_content` | دالة |
| `كوديبانجلا_كلي_جينيرات_هيدير` | `codebangla.cli.generate_header` | دالة |
| `كوديبانجلا_كلي_حمّل_إعداد` | `codebangla.cli.load_config` | دالة |
| `كوديبانجلا_كلي_شو_بروفيل_ريسولتس` | `codebangla.cli.show_profile_results` | دالة |
| `كوديبانجلا_كلي_شو_ريبل_هيلب` | `codebangla.cli.show_repl_help` | دالة |
| `كوديبانجلا_كلي_شو_كيوردس` | `codebangla.cli.show_keywords` | دالة |
| `كوديبانجلا_كلي_كود_بانجلا_كونتيكست` | `codebangla.cli.CodeBanglaContext` | دالة |
| `كوديبانجلا_كلي_واتش_اند_شغّل` | `codebangla.cli.watch_and_run` | دالة |
| `كوديبانجلا_مابينجس_جلب_بيثون_يكويفالينت` | `codebangla.mappings.get_python_equivalent` | دالة |
| `كوديبانجلا_مابينجس_جلب_كل_كيوردس` | `codebangla.mappings.get_all_keywords` | دالة |
| `كوديبانجلا_مابينجس_جلب_كيورد_حسب_كاتيجوري` | `codebangla.mappings.get_keyword_by_category` | دالة |
| `كوديبانجلا_مابينجس_جلب_كيورد_كاتيجوريس` | `codebangla.mappings.get_keyword_categories` | دالة |
| `كوديبانجلا_مابينجس_هل_فاليد_كيورد` | `codebangla.mappings.is_valid_keyword` | دالة |
| `كوديبانجلا_وتيلس_إنشاء_ساورك_طبّق` | `codebangla.utils.create_source_map` | دالة |
| `كوديبانجلا_وتيلس_بروفيل_بيرفورمانك` | `codebangla.utils.profile_performance` | دالة |
| `كوديبانجلا_وتيلس_بيرفورمانك_بروفيلير` | `codebangla.utils.PerformanceProfiler` | دالة |
| `كوديبانجلا_وتيلس_بيرفورمانك_بروفيلير_بروفيل` | `codebangla.utils.PerformanceProfiler.profile` | دالة |
| `كوديبانجلا_وتيلس_بيرفورمانك_بروفيلير_جلب_إحصاءات` | `codebangla.utils.PerformanceProfiler.get_stats` | دالة |
| `كوديبانجلا_وتيلس_بيرفورمانك_بروفيلير_ريسيت` | `codebangla.utils.PerformanceProfiler.reset` | دالة |
| `كوديبانجلا_وتيلس_تيمبوراري_ديريكتوري` | `codebangla.utils.temporary_directory` | دالة |
| `كوديبانجلا_وتيلس_جد_ينكومبليت_كيوردس` | `codebangla.utils.find_incomplete_keywords` | دالة |
| `كوديبانجلا_وتيلس_جلب_ذاكرة_مؤقتة` | `codebangla.utils.get_cache` | دالة |
| `كوديبانجلا_وتيلس_جلب_ملف_معلومات` | `codebangla.utils.get_file_info` | دالة |
| `كوديبانجلا_وتيلس_ديتيكت_ملف_ينكودينج` | `codebangla.utils.detect_file_encoding` | دالة |
| `كوديبانجلا_وتيلس_فاليدات_بانجلا_كود` | `codebangla.utils.validate_bangla_code` | دالة |
| `كوديبانجلا_وتيلس_فاليداتيون_خطأ` | `codebangla.utils.ValidationError` | دالة |
| `كوديبانجلا_وتيلس_فورمات_كود` | `codebangla.utils.format_code` | دالة |
| `كوديبانجلا_وتيلس_كالكولات_ملف_هاش` | `codebangla.utils.calculate_file_hash` | دالة |
| `كوديبانجلا_وتيلس_كود_بانجلا_خطأ` | `codebangla.utils.CodeBanglaError` | دالة |
| `كوديبانجلا_وتيلس_كونفيرت_بانجلا_نوميرالس` | `codebangla.utils.convert_bangla_numerals` | دالة |
| `كوديبانجلا_وتيلس_ملف_ماناجير` | `codebangla.utils.FileManager` | دالة |
| `كوديبانجلا_وتيلس_ملف_ماناجير_اقرأ_بانجلا_ملف` | `codebangla.utils.FileManager.read_bangla_file` | دالة |
| `كوديبانجلا_وتيلس_ملف_ماناجير_اكتب_بيثون_ملف` | `codebangla.utils.FileManager.write_python_file` | دالة |
| `كوديبانجلا_وتيلس_ملف_ماناجير_باكوب_ملف` | `codebangla.utils.FileManager.backup_file` | دالة |
| `كوديبانجلا_وتيلس_ميموري_ذاكرة_مؤقتة` | `codebangla.utils.MemoryCache` | دالة |
| `كوديبانجلا_وتيلس_ميموري_ذاكرة_مؤقتة_امسح` | `codebangla.utils.MemoryCache.clear` | دالة |
| `كوديبانجلا_وتيلس_ميموري_ذاكرة_مؤقتة_جلب` | `codebangla.utils.MemoryCache.get` | دالة |
| `كوديبانجلا_وتيلس_ميموري_ذاكرة_مؤقتة_حجم` | `codebangla.utils.MemoryCache.size` | دالة |
| `كوديبانجلا_وتيلس_ميموري_ذاكرة_مؤقتة_ضبط` | `codebangla.utils.MemoryCache.set` | دالة |
| `كوديبانجلا_وتيلس_نوميرال_كونفيرسيون_خطأ` | `codebangla.utils.NumeralConversionError` | دالة |
| `كوديبانجلا_وتيلس_هل_سيميلار_إلى_كيورد` | `codebangla.utils.is_similar_to_keyword` | دالة |
| `كوديبانجلا_وتيلس_يملك_ميكسيد_سكريبتس` | `codebangla.utils.has_mixed_scripts` | دالة |

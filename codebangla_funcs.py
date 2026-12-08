"""مولّد تلقائياً — مكتبة codebangla لـ APL.

مكتبة codebangla للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية codebangla، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CODEBANGLA_FUNCS = {
    "كوديبانجلا_ترانسبيلير_ادفانسيد_ترانسبيلير": "codebangla.transpiler.AdvancedTranspiler",
    "كوديبانجلا_ترانسبيلير_ادفانسيد_ترانسبيلير_ترانسبيل": "codebangla.transpiler.AdvancedTranspiler.transpile",
    "كوديبانجلا_ترانسبيلير_بانجلا_AST_ترانسفورمير": "codebangla.transpiler.BanglaASTTransformer",
    "كوديبانجلا_ترانسبيلير_بانجلا_AST_ترانسفورمير_فيسيت_فونكتيون_ديف": "codebangla.transpiler.BanglaASTTransformer.visit_FunctionDef",
    "كوديبانجلا_ترانسبيلير_بانجلا_AST_ترانسفورمير_فيسيت_كلاس_ديف": "codebangla.transpiler.BanglaASTTransformer.visit_ClassDef",
    "كوديبانجلا_ترانسبيلير_ترانسبيل": "codebangla.transpiler.transpile",
    "كوديبانجلا_ترانسبيلير_ترانسبيلاتيون_نتيجة": "codebangla.transpiler.TranspilationResult",
    "كوديبانجلا_ترانسبيلير_ترانسبيلير_إعداد": "codebangla.transpiler.TranspilerConfig",
    "كوديبانجلا_ترانسبيلير_ترانسبيلير_خطأ": "codebangla.transpiler.TranspilerError",
    "كوديبانجلا_ترانسبيلير_ترانسبيلير_خطأ_فورمات_ميساج": "codebangla.transpiler.TranspilerError.format_message",
    "كوديبانجلا_ترانسبيلير_سيمانتيك_ترانسبيلير_خطأ": "codebangla.transpiler.SemanticTranspilerError",
    "كوديبانجلا_ترانسبيلير_سينتاكس_ترانسبيلير_خطأ": "codebangla.transpiler.SyntaxTranspilerError",
    "كوديبانجلا_توكينيزير_إنشاء_توكينيزير": "codebangla.tokenizer.create_tokenizer",
    "كوديبانجلا_توكينيزير_ادفانسيد_توكينيزير": "codebangla.tokenizer.AdvancedTokenizer",
    "كوديبانجلا_توكينيزير_ادفانسيد_توكينيزير_توكينيز": "codebangla.tokenizer.AdvancedTokenizer.tokenize",
    "كوديبانجلا_توكينيزير_توكين_نوع": "codebangla.tokenizer.TokenType",
    "كوديبانجلا_توكينيزير_توكينيزاتيون_خطأ": "codebangla.tokenizer.TokenizationError",
    "كوديبانجلا_توكينيزير_كود_بانجلا_توكين": "codebangla.tokenizer.CodeBanglaToken",
    "كوديبانجلا_كلي_جلب_تيمبلات_كونتينت": "codebangla.cli.get_template_content",
    "كوديبانجلا_كلي_جينيرات_هيدير": "codebangla.cli.generate_header",
    "كوديبانجلا_كلي_حمّل_إعداد": "codebangla.cli.load_config",
    "كوديبانجلا_كلي_شو_بروفيل_ريسولتس": "codebangla.cli.show_profile_results",
    "كوديبانجلا_كلي_شو_ريبل_هيلب": "codebangla.cli.show_repl_help",
    "كوديبانجلا_كلي_شو_كيوردس": "codebangla.cli.show_keywords",
    "كوديبانجلا_كلي_كود_بانجلا_كونتيكست": "codebangla.cli.CodeBanglaContext",
    "كوديبانجلا_كلي_واتش_اند_شغّل": "codebangla.cli.watch_and_run",
    "كوديبانجلا_مابينجس_جلب_بيثون_يكويفالينت": "codebangla.mappings.get_python_equivalent",
    "كوديبانجلا_مابينجس_جلب_كل_كيوردس": "codebangla.mappings.get_all_keywords",
    "كوديبانجلا_مابينجس_جلب_كيورد_حسب_كاتيجوري": "codebangla.mappings.get_keyword_by_category",
    "كوديبانجلا_مابينجس_جلب_كيورد_كاتيجوريس": "codebangla.mappings.get_keyword_categories",
    "كوديبانجلا_مابينجس_هل_فاليد_كيورد": "codebangla.mappings.is_valid_keyword",
    "كوديبانجلا_وتيلس_إنشاء_ساورك_طبّق": "codebangla.utils.create_source_map",
    "كوديبانجلا_وتيلس_بروفيل_بيرفورمانك": "codebangla.utils.profile_performance",
    "كوديبانجلا_وتيلس_بيرفورمانك_بروفيلير": "codebangla.utils.PerformanceProfiler",
    "كوديبانجلا_وتيلس_بيرفورمانك_بروفيلير_بروفيل": "codebangla.utils.PerformanceProfiler.profile",
    "كوديبانجلا_وتيلس_بيرفورمانك_بروفيلير_جلب_إحصاءات": "codebangla.utils.PerformanceProfiler.get_stats",
    "كوديبانجلا_وتيلس_بيرفورمانك_بروفيلير_ريسيت": "codebangla.utils.PerformanceProfiler.reset",
    "كوديبانجلا_وتيلس_تيمبوراري_ديريكتوري": "codebangla.utils.temporary_directory",
    "كوديبانجلا_وتيلس_جد_ينكومبليت_كيوردس": "codebangla.utils.find_incomplete_keywords",
    "كوديبانجلا_وتيلس_جلب_ذاكرة_مؤقتة": "codebangla.utils.get_cache",
    "كوديبانجلا_وتيلس_جلب_ملف_معلومات": "codebangla.utils.get_file_info",
    "كوديبانجلا_وتيلس_ديتيكت_ملف_ينكودينج": "codebangla.utils.detect_file_encoding",
    "كوديبانجلا_وتيلس_فاليدات_بانجلا_كود": "codebangla.utils.validate_bangla_code",
    "كوديبانجلا_وتيلس_فاليداتيون_خطأ": "codebangla.utils.ValidationError",
    "كوديبانجلا_وتيلس_فورمات_كود": "codebangla.utils.format_code",
    "كوديبانجلا_وتيلس_كالكولات_ملف_هاش": "codebangla.utils.calculate_file_hash",
    "كوديبانجلا_وتيلس_كود_بانجلا_خطأ": "codebangla.utils.CodeBanglaError",
    "كوديبانجلا_وتيلس_كونفيرت_بانجلا_نوميرالس": "codebangla.utils.convert_bangla_numerals",
    "كوديبانجلا_وتيلس_ملف_ماناجير": "codebangla.utils.FileManager",
    "كوديبانجلا_وتيلس_ملف_ماناجير_اقرأ_بانجلا_ملف": "codebangla.utils.FileManager.read_bangla_file",
    "كوديبانجلا_وتيلس_ملف_ماناجير_اكتب_بيثون_ملف": "codebangla.utils.FileManager.write_python_file",
    "كوديبانجلا_وتيلس_ملف_ماناجير_باكوب_ملف": "codebangla.utils.FileManager.backup_file",
    "كوديبانجلا_وتيلس_ميموري_ذاكرة_مؤقتة": "codebangla.utils.MemoryCache",
    "كوديبانجلا_وتيلس_ميموري_ذاكرة_مؤقتة_امسح": "codebangla.utils.MemoryCache.clear",
    "كوديبانجلا_وتيلس_ميموري_ذاكرة_مؤقتة_جلب": "codebangla.utils.MemoryCache.get",
    "كوديبانجلا_وتيلس_ميموري_ذاكرة_مؤقتة_حجم": "codebangla.utils.MemoryCache.size",
    "كوديبانجلا_وتيلس_ميموري_ذاكرة_مؤقتة_ضبط": "codebangla.utils.MemoryCache.set",
    "كوديبانجلا_وتيلس_نوميرال_كونفيرسيون_خطأ": "codebangla.utils.NumeralConversionError",
    "كوديبانجلا_وتيلس_هل_سيميلار_إلى_كيورد": "codebangla.utils.is_similar_to_keyword",
    "كوديبانجلا_وتيلس_يملك_ميكسيد_سكريبتس": "codebangla.utils.has_mixed_scripts",
}

CODEBANGLA_CONSTS = {
}

IMPORT_MODULES = ['codebangla', 'codebangla.cli', 'codebangla.mappings', 'codebangla.tokenizer', 'codebangla.transpiler', 'codebangla.utils']
IMPORT_CHECK = r"(?<![\w.])(?:codebangla)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CODEBANGLA_HELP = [
    "# codebangla - مكتبة codebangla للغة APL",
]

_CODEBANGLA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _codebangla_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CODEBANGLA_CONSTS:
        return CODEBANGLA_CONSTS[word]
    if word in CODEBANGLA_FUNCS:
        return CODEBANGLA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CODEBANGLA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CODEBANGLA_TOKEN.sub(_codebangla_replace, text)

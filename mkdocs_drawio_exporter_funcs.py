"""مولّد تلقائياً — مكتبة mkdocs_drawio_exporter لـ APL.

مكتبة mkdocs_drawio_exporter للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_drawio_exporter، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_DRAWIO_EXPORTER_FUNCS = {
    "مكتبة_بلوجين_دراو_يو_يكسبورتير_بلوجين": "mkdocs_drawio_exporter.plugin.DrawIoExporterPlugin",
    "مكتبة_بلوجين_دراو_يو_يكسبورتير_بلوجين_عند_إعداد": "mkdocs_drawio_exporter.plugin.DrawIoExporterPlugin.on_config",
    "مكتبة_بلوجين_دراو_يو_يكسبورتير_بلوجين_عند_باج_ماركدون": "mkdocs_drawio_exporter.plugin.DrawIoExporterPlugin.on_page_markdown",
    "مكتبة_بلوجين_دراو_يو_يكسبورتير_بلوجين_عند_بوست_بويلد": "mkdocs_drawio_exporter.plugin.DrawIoExporterPlugin.on_post_build",
    "مكتبة_بلوجين_دراو_يو_يكسبورتير_بلوجين_عند_فيليس": "mkdocs_drawio_exporter.plugin.DrawIoExporterPlugin.on_files",
    "مكتبة_يكسبورتير_دراو_يو_يكسبورتير": "mkdocs_drawio_exporter.exporter.DrawIoExporter",
    "مكتبة_يكسبورتير_دراو_يو_يكسبورتير_بريبار_دراويو_يكسيكوتابل": "mkdocs_drawio_exporter.exporter.DrawIoExporter.prepare_drawio_executable",
    "مكتبة_يكسبورتير_دراو_يو_يكسبورتير_بريبار_ذاكرة_مؤقتة_دير": "mkdocs_drawio_exporter.exporter.DrawIoExporter.prepare_cache_dir",
    "مكتبة_يكسبورتير_دراو_يو_يكسبورتير_دراويو_يكسيكوتابل_باثس": "mkdocs_drawio_exporter.exporter.DrawIoExporter.drawio_executable_paths",
    "مكتبة_يكسبورتير_دراو_يو_يكسبورتير_ريوريت_يماج_يمبيدس": "mkdocs_drawio_exporter.exporter.DrawIoExporter.rewrite_image_embeds",
    "مكتبة_يكسبورتير_دراو_يو_يكسبورتير_صفّي_ذاكرة_مؤقتة_فيليس": "mkdocs_drawio_exporter.exporter.DrawIoExporter.filter_cache_files",
    "مكتبة_يكسبورتير_دراو_يو_يكسبورتير_فاليدات_إعداد": "mkdocs_drawio_exporter.exporter.DrawIoExporter.validate_config",
    "مكتبة_يكسبورتير_دراو_يو_يكسبورتير_ماك_ذاكرة_مؤقتة_فيلينام": "mkdocs_drawio_exporter.exporter.DrawIoExporter.make_cache_filename",
    "مكتبة_يكسبورتير_دراو_يو_يكسبورتير_وس_مخزّن_ملف": "mkdocs_drawio_exporter.exporter.DrawIoExporter.use_cached_file",
    "مكتبة_يكسبورتير_دراو_يو_يكسبورتير_يكسبورت_ملف": "mkdocs_drawio_exporter.exporter.DrawIoExporter.export_file",
    "مكتبة_يكسبورتير_دراو_يو_يكسبورتير_ينسور_ملف_مخزّن": "mkdocs_drawio_exporter.exporter.DrawIoExporter.ensure_file_cached",
    "مكتبة_يكسبورتير_ساورك": "mkdocs_drawio_exporter.exporter.Source",
    "مكتبة_يكسبورتير_ساورك_ريسولف_ريل_مسار": "mkdocs_drawio_exporter.exporter.Source.resolve_rel_path",
    "مكتبة_يكسبورتير_كونفيجوراتيون": "mkdocs_drawio_exporter.exporter.Configuration",
    "مكتبة_يكسبورتير_كونفيجوراتيون_خطأ": "mkdocs_drawio_exporter.exporter.ConfigurationError",
    "مكتبة_يكسبورتير_كونفيجوراتيون_خطأ_دراويو_يكسيكوتابل": "mkdocs_drawio_exporter.exporter.ConfigurationError.drawio_executable",
}

MKDOCS_DRAWIO_EXPORTER_CONSTS = {
}

IMPORT_MODULES = ['mkdocs_drawio_exporter', 'mkdocs_drawio_exporter.exporter', 'mkdocs_drawio_exporter.plugin']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_drawio_exporter)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_DRAWIO_EXPORTER_HELP = [
    "# mkdocs_drawio_exporter - مكتبة mkdocs_drawio_exporter للغة APL",
]

_MKDOCS_DRAWIO_EXPORTER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_drawio_exporter_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_DRAWIO_EXPORTER_CONSTS:
        return MKDOCS_DRAWIO_EXPORTER_CONSTS[word]
    if word in MKDOCS_DRAWIO_EXPORTER_FUNCS:
        return MKDOCS_DRAWIO_EXPORTER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_DRAWIO_EXPORTER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_DRAWIO_EXPORTER_TOKEN.sub(_mkdocs_drawio_exporter_replace, text)

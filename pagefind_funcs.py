"""مولّد تلقائياً — مكتبة pagefind لـ APL.

مكتبة pagefind للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pagefind، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PAGEFIND_FUNCS = {
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_أضف_دير_ريكويست": "pagefind.service.types.InternalAddDirRequest",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_أضف_ريكورد_ريكويست": "pagefind.service.types.InternalAddRecordRequest",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_أضف_ملف_ريكويست": "pagefind.service.types.InternalAddFileRequest",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_احذف_فهرس_ريسبونس": "pagefind.service.types.InternalDeleteIndexResponse",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_احذف_فهرس_ريكويست": "pagefind.service.types.InternalDeleteIndexRequest",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_اكتب_فيليس_ريسبونس": "pagefind.service.types.InternalWriteFilesResponse",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_اكتب_فيليس_ريكويست": "pagefind.service.types.InternalWriteFilesRequest",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_باجيفيند_سيرفيك_إعداد": "pagefind.service.types.InternalPagefindServiceConfig",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_جديد_فهرس_ريسبونس": "pagefind.service.types.InternalNewIndexResponse",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_جديد_فهرس_ريكويست": "pagefind.service.types.InternalNewIndexRequest",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_جلب_فيليس_ريسبونس": "pagefind.service.types.InternalGetFilesResponse",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_جلب_فيليس_ريكويست": "pagefind.service.types.InternalGetFilesRequest",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_ديكوديد_ملف": "pagefind.service.types.InternalDecodedFile",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_ريسبونس_خطأ": "pagefind.service.types.InternalResponseError",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_ريسبونس_رد_نداء": "pagefind.service.types.InternalResponseCallback",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_ريسبونس_نوع": "pagefind.service.types.InternalResponseType",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_ريكويست_نوع": "pagefind.service.types.InternalRequestType",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_سيرفيك_ريسبونس": "pagefind.service.types.InternalServiceResponse",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_سيرفيك_ريكويست": "pagefind.service.types.InternalServiceRequest",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_سينثيتيك_ملف": "pagefind.service.types.InternalSyntheticFile",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_ينديكسيد_دير_ريسبونس": "pagefind.service.types.InternalIndexedDirResponse",
    "باجيفيند_سيرفيك_أنواع_ينتيرنال_ينديكسيد_ملف_ريسبونس": "pagefind.service.types.InternalIndexedFileResponse",
    "باجيفيند_سيرفيك_باجيفيند_سيرفيك": "pagefind.service.PagefindService",
    "باجيفيند_سيرفيك_باجيفيند_سيرفيك_أغلق": "pagefind.service.PagefindService.close",
    "باجيفيند_سيرفيك_باجيفيند_سيرفيك_إنشاء_فهرس": "pagefind.service.PagefindService.create_index",
    "باجيفيند_سيرفيك_باجيفيند_سيرفيك_سيند": "pagefind.service.PagefindService.send",
    "باجيفيند_سيرفيك_باجيفيند_سيرفيك_لاونتش": "pagefind.service.PagefindService.launch",
    "باجيفيند_سيرفيك_جلب_يكسيكوتابل": "pagefind.service.get_executable",
    "باجيفيند_فهرس_باجيفيند_فهرس": "pagefind.index.PagefindIndex",
    "باجيفيند_فهرس_باجيفيند_فهرس_أضف_ديريكتوري": "pagefind.index.PagefindIndex.add_directory",
    "باجيفيند_فهرس_باجيفيند_فهرس_أضف_كوستوم_ريكورد": "pagefind.index.PagefindIndex.add_custom_record",
    "باجيفيند_فهرس_باجيفيند_فهرس_أضف_هتمل_ملف": "pagefind.index.PagefindIndex.add_html_file",
    "باجيفيند_فهرس_باجيفيند_فهرس_احذف_فهرس": "pagefind.index.PagefindIndex.delete_index",
    "باجيفيند_فهرس_باجيفيند_فهرس_اكتب_فيليس": "pagefind.index.PagefindIndex.write_files",
    "باجيفيند_فهرس_باجيفيند_فهرس_جلب_فيليس": "pagefind.index.PagefindIndex.get_files",
    "باجيفيند_فهرس_فهرس_إعداد": "pagefind.index.IndexConfig",
}

PAGEFIND_CONSTS = {
    "باجيفيند_سيرفيك_TYPE_تشيكينج": "pagefind.service.TYPE_CHECKING",
}

IMPORT_MODULES = ['pagefind', 'pagefind.index', 'pagefind.service', 'pagefind.service.types']
IMPORT_CHECK = r"(?<![\w.])(?:pagefind)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PAGEFIND_HELP = [
    "# pagefind - مكتبة pagefind للغة APL",
]

_PAGEFIND_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pagefind_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PAGEFIND_CONSTS:
        return PAGEFIND_CONSTS[word]
    if word in PAGEFIND_FUNCS:
        return PAGEFIND_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PAGEFIND_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PAGEFIND_TOKEN.sub(_pagefind_replace, text)

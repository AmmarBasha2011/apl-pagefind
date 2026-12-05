# مكتبة pagefind للغة APL

مكتبة pagefind للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pagefind`.

## التثبيت

```
عمار مكتبة تحميل pagefind
```

أو من داخل مشروعك:

```apl
استورد pagefind
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pagefind`، فلازم تكون متسطبة:

```
pip install pagefind
```

## الكلمات اللي بتضيفها

**37 عنصراً عربياً** (الدوال: 36، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_أضف_دير_ريكويست` | `pagefind.service.types.InternalAddDirRequest` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_أضف_ريكورد_ريكويست` | `pagefind.service.types.InternalAddRecordRequest` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_أضف_ملف_ريكويست` | `pagefind.service.types.InternalAddFileRequest` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_احذف_فهرس_ريسبونس` | `pagefind.service.types.InternalDeleteIndexResponse` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_احذف_فهرس_ريكويست` | `pagefind.service.types.InternalDeleteIndexRequest` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_اكتب_فيليس_ريسبونس` | `pagefind.service.types.InternalWriteFilesResponse` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_اكتب_فيليس_ريكويست` | `pagefind.service.types.InternalWriteFilesRequest` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_باجيفيند_سيرفيك_إعداد` | `pagefind.service.types.InternalPagefindServiceConfig` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_جديد_فهرس_ريسبونس` | `pagefind.service.types.InternalNewIndexResponse` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_جديد_فهرس_ريكويست` | `pagefind.service.types.InternalNewIndexRequest` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_جلب_فيليس_ريسبونس` | `pagefind.service.types.InternalGetFilesResponse` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_جلب_فيليس_ريكويست` | `pagefind.service.types.InternalGetFilesRequest` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_ديكوديد_ملف` | `pagefind.service.types.InternalDecodedFile` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_ريسبونس_خطأ` | `pagefind.service.types.InternalResponseError` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_ريسبونس_رد_نداء` | `pagefind.service.types.InternalResponseCallback` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_ريسبونس_نوع` | `pagefind.service.types.InternalResponseType` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_ريكويست_نوع` | `pagefind.service.types.InternalRequestType` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_سيرفيك_ريسبونس` | `pagefind.service.types.InternalServiceResponse` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_سيرفيك_ريكويست` | `pagefind.service.types.InternalServiceRequest` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_سينثيتيك_ملف` | `pagefind.service.types.InternalSyntheticFile` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_ينديكسيد_دير_ريسبونس` | `pagefind.service.types.InternalIndexedDirResponse` | دالة |
| `باجيفيند_سيرفيك_أنواع_ينتيرنال_ينديكسيد_ملف_ريسبونس` | `pagefind.service.types.InternalIndexedFileResponse` | دالة |
| `باجيفيند_سيرفيك_باجيفيند_سيرفيك` | `pagefind.service.PagefindService` | دالة |
| `باجيفيند_سيرفيك_باجيفيند_سيرفيك_أغلق` | `pagefind.service.PagefindService.close` | دالة |
| `باجيفيند_سيرفيك_باجيفيند_سيرفيك_إنشاء_فهرس` | `pagefind.service.PagefindService.create_index` | دالة |
| `باجيفيند_سيرفيك_باجيفيند_سيرفيك_سيند` | `pagefind.service.PagefindService.send` | دالة |
| `باجيفيند_سيرفيك_باجيفيند_سيرفيك_لاونتش` | `pagefind.service.PagefindService.launch` | دالة |
| `باجيفيند_سيرفيك_جلب_يكسيكوتابل` | `pagefind.service.get_executable` | دالة |
| `باجيفيند_فهرس_باجيفيند_فهرس` | `pagefind.index.PagefindIndex` | دالة |
| `باجيفيند_فهرس_باجيفيند_فهرس_أضف_ديريكتوري` | `pagefind.index.PagefindIndex.add_directory` | دالة |
| `باجيفيند_فهرس_باجيفيند_فهرس_أضف_كوستوم_ريكورد` | `pagefind.index.PagefindIndex.add_custom_record` | دالة |
| `باجيفيند_فهرس_باجيفيند_فهرس_أضف_هتمل_ملف` | `pagefind.index.PagefindIndex.add_html_file` | دالة |
| `باجيفيند_فهرس_باجيفيند_فهرس_احذف_فهرس` | `pagefind.index.PagefindIndex.delete_index` | دالة |
| `باجيفيند_فهرس_باجيفيند_فهرس_اكتب_فيليس` | `pagefind.index.PagefindIndex.write_files` | دالة |
| `باجيفيند_فهرس_باجيفيند_فهرس_جلب_فيليس` | `pagefind.index.PagefindIndex.get_files` | دالة |
| `باجيفيند_فهرس_فهرس_إعداد` | `pagefind.index.IndexConfig` | دالة |
| `باجيفيند_سيرفيك_TYPE_تشيكينج` | `pagefind.service.TYPE_CHECKING` | ثابت |

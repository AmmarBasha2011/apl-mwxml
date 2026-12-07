# مكتبة mwxml للغة APL

مكتبة mwxml للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mwxml`.

## التثبيت

```
عمار مكتبة تحميل mwxml
```

أو من داخل مشروعك:

```apl
استورد mwxml
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mwxml`، فلازم تكون متسطبة:

```
pip install mwxml
```

## الكلمات اللي بتضيفها

**39 عنصراً عربياً** (الدوال: 39، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `موكسمل_يتيراتيون_باج_باج` | `mwxml.iteration.page.Page` | دالة |
| `موكسمل_يتيراتيون_باج_باج_حمّل_ريفيسيونس` | `mwxml.iteration.page.Page.load_revisions` | دالة |
| `موكسمل_يتيراتيون_باج_باج_فروم_يليمينت` | `mwxml.iteration.page.Page.from_element` | دالة |
| `موكسمل_يتيراتيون_باج_باج_ينيتياليز` | `mwxml.iteration.page.Page.initialize` | دالة |
| `موكسمل_يتيراتيون_باج_نورماليز_تيتل` | `mwxml.iteration.page.normalize_title` | دالة |
| `موكسمل_يتيراتيون_باج_يكستراكت_ناميسباك` | `mwxml.iteration.page.extract_namespace` | دالة |
| `موكسمل_يتيراتيون_ريفيسيون_ريفيسيون` | `mwxml.iteration.revision.Revision` | دالة |
| `موكسمل_يتيراتيون_ريفيسيون_ريفيسيون_فروم_يليمينت` | `mwxml.iteration.revision.Revision.from_element` | دالة |
| `موكسمل_يتيراتيون_سجل_عنصر_سجل_عنصر` | `mwxml.iteration.log_item.LogItem` | دالة |
| `موكسمل_يتيراتيون_سجل_عنصر_سجل_عنصر_فروم_يليمينت` | `mwxml.iteration.log_item.LogItem.from_element` | دالة |
| `موكسمل_يتيراتيون_سلوتس_سلوتس` | `mwxml.iteration.slots.Slots` | دالة |
| `موكسمل_يتيراتيون_سلوتس_كونتينت` | `mwxml.iteration.slots.Content` | دالة |
| `موكسمل_يتيراتيون_سلوتس_كونتينت_فروم_يليمينت` | `mwxml.iteration.slots.Content.from_element` | دالة |
| `موكسمل_يتيراتيون_سيت_معلومات_سيت_معلومات` | `mwxml.iteration.site_info.SiteInfo` | دالة |
| `موكسمل_يتيراتيون_سيت_معلومات_سيت_معلومات_حمّل_ناميسباسيس` | `mwxml.iteration.site_info.SiteInfo.load_namespaces` | دالة |
| `موكسمل_يتيراتيون_سيت_معلومات_سيت_معلومات_فروم_يليمينت` | `mwxml.iteration.site_info.SiteInfo.from_element` | دالة |
| `موكسمل_يتيراتيون_سيت_معلومات_سيت_معلومات_ينيتياليز` | `mwxml.iteration.site_info.SiteInfo.initialize` | دالة |
| `موكسمل_يتيراتيون_فرّغ_فرّغ` | `mwxml.iteration.dump.Dump` | دالة |
| `موكسمل_يتيراتيون_فرّغ_فرّغ_بروسيس_عنصر` | `mwxml.iteration.dump.Dump.process_item` | دالة |
| `موكسمل_يتيراتيون_فرّغ_فرّغ_حمّل_عناصر` | `mwxml.iteration.dump.Dump.load_items` | دالة |
| `موكسمل_يتيراتيون_فرّغ_فرّغ_فروم_باج_كسمل` | `mwxml.iteration.dump.Dump.from_page_xml` | دالة |
| `موكسمل_يتيراتيون_فرّغ_فرّغ_فروم_ملف` | `mwxml.iteration.dump.Dump.from_file` | دالة |
| `موكسمل_يتيراتيون_فرّغ_فرّغ_فروم_يليمينت` | `mwxml.iteration.dump.Dump.from_element` | دالة |
| `موكسمل_يتيراتيون_ناميسباك_ناميسباك` | `mwxml.iteration.namespace.Namespace` | دالة |
| `موكسمل_يتيراتيون_ناميسباك_ناميسباك_فروم_يليمينت` | `mwxml.iteration.namespace.Namespace.from_element` | دالة |
| `موكسمل_يتيراتيون_وتيل_استهلك_تاجس` | `mwxml.iteration.util.consume_tags` | دالة |
| `موكسمل_يتيراتيون_وسير_وسير` | `mwxml.iteration.user.User` | دالة |
| `موكسمل_يتيراتيون_وسير_وسير_فروم_يليمينت` | `mwxml.iteration.user.User.from_element` | دالة |
| `موكسمل_يرورس_مالفورميد_XML` | `mwxml.errors.MalformedXML` | دالة |
| `موكسمل_يليمينت_مكرر_تريم_نس` | `mwxml.element_iterator.trim_ns` | دالة |
| `موكسمل_يليمينت_مكرر_يفينت_بوينتير` | `mwxml.element_iterator.EventPointer` | دالة |
| `موكسمل_يليمينت_مكرر_يفينت_بوينتير_ديبث` | `mwxml.element_iterator.EventPointer.depth` | دالة |
| `موكسمل_يليمينت_مكرر_يفينت_بوينتير_فروم_ملف` | `mwxml.element_iterator.EventPointer.from_file` | دالة |
| `موكسمل_يليمينت_مكرر_يليمينت_مكرر` | `mwxml.element_iterator.ElementIterator` | دالة |
| `موكسمل_يليمينت_مكرر_يليمينت_مكرر_اتر` | `mwxml.element_iterator.ElementIterator.attr` | دالة |
| `موكسمل_يليمينت_مكرر_يليمينت_مكرر_امسح` | `mwxml.element_iterator.ElementIterator.clear` | دالة |
| `موكسمل_يليمينت_مكرر_يليمينت_مكرر_فروم_ملف` | `mwxml.element_iterator.ElementIterator.from_file` | دالة |
| `موكسمل_يليمينت_مكرر_يليمينت_مكرر_فروم_نص` | `mwxml.element_iterator.ElementIterator.from_string` | دالة |
| `موكسمل_يليمينت_مكرر_يليمينت_مكرر_كومبليت` | `mwxml.element_iterator.ElementIterator.complete` | دالة |

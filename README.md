Last updated: 2026-12-01

# مكتبة diskcache للغة APL

تخزين مؤقت على القرص. كلمات عربية للغة APL تلف حزمة Python الحقيقية `diskcache`.

## التثبيت

```
عمار مكتبة تحميل diskcache
```

أو من داخل مشروعك:

```apl
استورد diskcache
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `diskcache`، فلازم تكون متسطبة:

```
pip install diskcache
```

## الكلمات اللي بتضيفها

**127 عنصراً عربياً** (الدوال: 121، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديسك_كاش_بيرسيستينت_ديكوي` | `diskcache.persistent.Deque` | دالة |
| `ديسك_كاش_بيرسيستينت_ديكوي_ألحق` | `diskcache.persistent.Deque.append` | دالة |
| `ديسك_كاش_بيرسيستينت_ديكوي_ابيندليفت` | `diskcache.persistent.Deque.appendleft` | دالة |
| `ديسك_كاش_بيرسيستينت_ديكوي_احذف` | `diskcache.persistent.Deque.remove` | دالة |
| `ديسك_كاش_بيرسيستينت_ديكوي_اسحب` | `diskcache.persistent.Deque.pop` | دالة |
| `ديسك_كاش_بيرسيستينت_ديكوي_اطّلع` | `diskcache.persistent.Deque.peek` | دالة |
| `ديسك_كاش_بيرسيستينت_ديكوي_اعكس` | `diskcache.persistent.Deque.reverse` | دالة |
| `ديسك_كاش_بيرسيستينت_ديكوي_امسح` | `diskcache.persistent.Deque.clear` | دالة |
| `ديسك_كاش_بيرسيستينت_ديكوي_انسخ` | `diskcache.persistent.Deque.copy` | دالة |
| `ديسك_كاش_بيرسيستينت_ديكوي_بوبليفت` | `diskcache.persistent.Deque.popleft` | دالة |
| `ديسك_كاش_بيرسيستينت_ديكوي_بيكليفت` | `diskcache.persistent.Deque.peekleft` | دالة |
| `ديسك_كاش_بيرسيستينت_ديكوي_ترانساكت` | `diskcache.persistent.Deque.transact` | دالة |
| `ديسك_كاش_بيرسيستينت_ديكوي_دوّر` | `diskcache.persistent.Deque.rotate` | دالة |
| `ديسك_كاش_بيرسيستينت_ديكوي_عدد` | `diskcache.persistent.Deque.count` | دالة |
| `ديسك_كاش_بيرسيستينت_ديكوي_فرومكاتش` | `diskcache.persistent.Deque.fromcache` | دالة |
| `ديسك_كاش_بيرسيستينت_ديكوي_مدّد` | `diskcache.persistent.Deque.extend` | دالة |
| `ديسك_كاش_بيرسيستينت_ديكوي_يكستيندليفت` | `diskcache.persistent.Deque.extendleft` | دالة |
| `ديسك_كاش_بيرسيستينت_فهرس` | `diskcache.persistent.Index` | دالة |
| `ديسك_كاش_بيرسيستينت_فهرس_اسحب` | `diskcache.persistent.Index.pop` | دالة |
| `ديسك_كاش_بيرسيستينت_فهرس_اسحب_عنصراً` | `diskcache.persistent.Index.popitem` | دالة |
| `ديسك_كاش_بيرسيستينت_فهرس_امسح` | `diskcache.persistent.Index.clear` | دالة |
| `ديسك_كاش_بيرسيستينت_فهرس_بوش` | `diskcache.persistent.Index.push` | دالة |
| `ديسك_كاش_بيرسيستينت_فهرس_بول` | `diskcache.persistent.Index.pull` | دالة |
| `ديسك_كاش_بيرسيستينت_فهرس_بيكيتيم` | `diskcache.persistent.Index.peekitem` | دالة |
| `ديسك_كاش_بيرسيستينت_فهرس_ترانساكت` | `diskcache.persistent.Index.transact` | دالة |
| `ديسك_كاش_بيرسيستينت_فهرس_ضبط_افتراضي` | `diskcache.persistent.Index.setdefault` | دالة |
| `ديسك_كاش_بيرسيستينت_فهرس_عناصر` | `diskcache.persistent.Index.items` | دالة |
| `ديسك_كاش_بيرسيستينت_فهرس_فرومكاتش` | `diskcache.persistent.Index.fromcache` | دالة |
| `ديسك_كاش_بيرسيستينت_فهرس_قيم` | `diskcache.persistent.Index.values` | دالة |
| `ديسك_كاش_بيرسيستينت_فهرس_مفاتيح` | `diskcache.persistent.Index.keys` | دالة |
| `ديسك_كاش_بيرسيستينت_فهرس_ميمويز` | `diskcache.persistent.Index.memoize` | دالة |
| `ديسك_كاش_ريسيبيس_R_قفل` | `diskcache.recipes.RLock` | دالة |
| `ديسك_كاش_ريسيبيس_R_قفل_اكوير` | `diskcache.recipes.RLock.acquire` | دالة |
| `ديسك_كاش_ريسيبيس_R_قفل_ريليس` | `diskcache.recipes.RLock.release` | دالة |
| `ديسك_كاش_ريسيبيس_افيراجير` | `diskcache.recipes.Averager` | دالة |
| `ديسك_كاش_ريسيبيس_افيراجير_أضف` | `diskcache.recipes.Averager.add` | دالة |
| `ديسك_كاش_ريسيبيس_افيراجير_اسحب` | `diskcache.recipes.Averager.pop` | دالة |
| `ديسك_كاش_ريسيبيس_افيراجير_جلب` | `diskcache.recipes.Averager.get` | دالة |
| `ديسك_كاش_ريسيبيس_بارير` | `diskcache.recipes.barrier` | دالة |
| `ديسك_كاش_ريسيبيس_باونديد_سيمافور` | `diskcache.recipes.BoundedSemaphore` | دالة |
| `ديسك_كاش_ريسيبيس_باونديد_سيمافور_اكوير` | `diskcache.recipes.BoundedSemaphore.acquire` | دالة |
| `ديسك_كاش_ريسيبيس_باونديد_سيمافور_ريليس` | `diskcache.recipes.BoundedSemaphore.release` | دالة |
| `ديسك_كاش_ريسيبيس_ثروتل` | `diskcache.recipes.throttle` | دالة |
| `ديسك_كاش_ريسيبيس_قفل` | `diskcache.recipes.Lock` | دالة |
| `ديسك_كاش_ريسيبيس_قفل_اكوير` | `diskcache.recipes.Lock.acquire` | دالة |
| `ديسك_كاش_ريسيبيس_قفل_ريليس` | `diskcache.recipes.Lock.release` | دالة |
| `ديسك_كاش_ريسيبيس_قفل_لوكيد` | `diskcache.recipes.Lock.locked` | دالة |
| `ديسك_كاش_ريسيبيس_ميمويز_ستامبيد` | `diskcache.recipes.memoize_stampede` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة` | `diskcache.fanout.FanoutCache` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_أسقط_تاج_فهرس` | `diskcache.fanout.FanoutCache.drop_tag_index` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_أضف` | `diskcache.fanout.FanoutCache.add` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_أغلق` | `diskcache.fanout.FanoutCache.close` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_إحصاءات` | `diskcache.fanout.FanoutCache.stats` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_إنشاء_تاج_فهرس` | `diskcache.fanout.FanoutCache.create_tag_index` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_احذف` | `diskcache.fanout.FanoutCache.delete` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_اسحب` | `diskcache.fanout.FanoutCache.pop` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_اقرأ` | `diskcache.fanout.FanoutCache.read` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_امسح` | `diskcache.fanout.FanoutCache.clear` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_انتهاء` | `diskcache.fanout.FanoutCache.expire` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_تاوتش` | `diskcache.fanout.FanoutCache.touch` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_ترانساكت` | `diskcache.fanout.FanoutCache.transact` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_تشيك` | `diskcache.fanout.FanoutCache.check` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_جلب` | `diskcache.fanout.FanoutCache.get` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_ديكر` | `diskcache.fanout.FanoutCache.decr` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_ديكوي` | `diskcache.fanout.FanoutCache.deque` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة` | `diskcache.fanout.FanoutCache.cache` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_ريسيت` | `diskcache.fanout.FanoutCache.reset` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_ضبط` | `diskcache.fanout.FanoutCache.set` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_فهرس` | `diskcache.fanout.FanoutCache.index` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_فولوم` | `diskcache.fanout.FanoutCache.volume` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_كول` | `diskcache.fanout.FanoutCache.cull` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_ميمويز` | `diskcache.fanout.FanoutCache.memoize` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_يفيكت` | `diskcache.fanout.FanoutCache.evict` | دالة |
| `ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_ينكر` | `diskcache.fanout.FanoutCache.incr` | دالة |
| `ديسك_كاش_كور_JSON_ديسك` | `diskcache.core.JSONDisk` | دالة |
| `ديسك_كاش_كور_JSON_ديسك_بوت` | `diskcache.core.JSONDisk.put` | دالة |
| `ديسك_كاش_كور_JSON_ديسك_جلب` | `diskcache.core.JSONDisk.get` | دالة |
| `ديسك_كاش_كور_JSON_ديسك_ستور` | `diskcache.core.JSONDisk.store` | دالة |
| `ديسك_كاش_كور_JSON_ديسك_فيتش` | `diskcache.core.JSONDisk.fetch` | دالة |
| `ديسك_كاش_كور_ارجس_إلى_مفتاح` | `diskcache.core.args_to_key` | دالة |
| `ديسك_كاش_كور_ديسك` | `diskcache.core.Disk` | دالة |
| `ديسك_كاش_كور_ديسك_احذف` | `diskcache.core.Disk.remove` | دالة |
| `ديسك_كاش_كور_ديسك_بوت` | `diskcache.core.Disk.put` | دالة |
| `ديسك_كاش_كور_ديسك_جلب` | `diskcache.core.Disk.get` | دالة |
| `ديسك_كاش_كور_ديسك_ستور` | `diskcache.core.Disk.store` | دالة |
| `ديسك_كاش_كور_ديسك_فيتش` | `diskcache.core.Disk.fetch` | دالة |
| `ديسك_كاش_كور_ديسك_فيلينام` | `diskcache.core.Disk.filename` | دالة |
| `ديسك_كاش_كور_ديسك_هاش` | `diskcache.core.Disk.hash` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة` | `diskcache.core.Cache` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_أسقط_تاج_فهرس` | `diskcache.core.Cache.drop_tag_index` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_أضف` | `diskcache.core.Cache.add` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_أغلق` | `diskcache.core.Cache.close` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_إحصاءات` | `diskcache.core.Cache.stats` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_إنشاء_تاج_فهرس` | `diskcache.core.Cache.create_tag_index` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_احذف` | `diskcache.core.Cache.delete` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_اسحب` | `diskcache.core.Cache.pop` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_اطّلع` | `diskcache.core.Cache.peek` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_اقرأ` | `diskcache.core.Cache.read` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_امسح` | `diskcache.core.Cache.clear` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_انتهاء` | `diskcache.core.Cache.expire` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_بوش` | `diskcache.core.Cache.push` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_بول` | `diskcache.core.Cache.pull` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_بيكيتيم` | `diskcache.core.Cache.peekitem` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_تاوتش` | `diskcache.core.Cache.touch` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_ترانساكت` | `diskcache.core.Cache.transact` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_تشيك` | `diskcache.core.Cache.check` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_جلب` | `diskcache.core.Cache.get` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_ديكر` | `diskcache.core.Cache.decr` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_ريسيت` | `diskcache.core.Cache.reset` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_ضبط` | `diskcache.core.Cache.set` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_فولوم` | `diskcache.core.Cache.volume` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_كول` | `diskcache.core.Cache.cull` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_ميمويز` | `diskcache.core.Cache.memoize` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_يتيركيس` | `diskcache.core.Cache.iterkeys` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_يفيكت` | `diskcache.core.Cache.evict` | دالة |
| `ديسك_كاش_كور_ذاكرة_مؤقتة_ينكر` | `diskcache.core.Cache.incr` | دالة |
| `ديسك_كاش_كور_فول_اسم` | `diskcache.core.full_name` | دالة |
| `ديسك_كاش_كور_كونستانت` | `diskcache.core.Constant` | دالة |
| `ديسك_كاش_كور_مهلة` | `diskcache.core.Timeout` | دالة |
| `ديسك_كاش_كور_ونكنون_ملف_وارنينج` | `diskcache.core.UnknownFileWarning` | دالة |
| `ديسك_كاش_كور_يمبتي_دير_وارنينج` | `diskcache.core.EmptyDirWarning` | دالة |
| `ديسك_كاش_كور_MODE_NONE` | `diskcache.core.MODE_NONE` | ثابت |
| `ديسك_كاش_كور_MODE_RAW` | `diskcache.core.MODE_RAW` | ثابت |
| `ديسك_كاش_كور_MODE_TEXT` | `diskcache.core.MODE_TEXT` | ثابت |
| `ديسك_كاش_كور_MODE_بيكل` | `diskcache.core.MODE_PICKLE` | ثابت |
| `ديسك_كاش_كور_MODE_بيناري` | `diskcache.core.MODE_BINARY` | ثابت |
| `ديسك_كاش_كور_دبنام` | `diskcache.core.DBNAME` | ثابت |

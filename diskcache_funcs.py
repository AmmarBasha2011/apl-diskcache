"""مولّد تلقائياً — مكتبة diskcache لـ APL.

تخزين مؤقت على القرص.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية diskcache، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DISKCACHE_FUNCS = {
    "ديسك_كاش_بيرسيستينت_ديكوي": "diskcache.persistent.Deque",
    "ديسك_كاش_بيرسيستينت_ديكوي_ألحق": "diskcache.persistent.Deque.append",
    "ديسك_كاش_بيرسيستينت_ديكوي_ابيندليفت": "diskcache.persistent.Deque.appendleft",
    "ديسك_كاش_بيرسيستينت_ديكوي_احذف": "diskcache.persistent.Deque.remove",
    "ديسك_كاش_بيرسيستينت_ديكوي_اسحب": "diskcache.persistent.Deque.pop",
    "ديسك_كاش_بيرسيستينت_ديكوي_اطّلع": "diskcache.persistent.Deque.peek",
    "ديسك_كاش_بيرسيستينت_ديكوي_اعكس": "diskcache.persistent.Deque.reverse",
    "ديسك_كاش_بيرسيستينت_ديكوي_امسح": "diskcache.persistent.Deque.clear",
    "ديسك_كاش_بيرسيستينت_ديكوي_انسخ": "diskcache.persistent.Deque.copy",
    "ديسك_كاش_بيرسيستينت_ديكوي_بوبليفت": "diskcache.persistent.Deque.popleft",
    "ديسك_كاش_بيرسيستينت_ديكوي_بيكليفت": "diskcache.persistent.Deque.peekleft",
    "ديسك_كاش_بيرسيستينت_ديكوي_ترانساكت": "diskcache.persistent.Deque.transact",
    "ديسك_كاش_بيرسيستينت_ديكوي_دوّر": "diskcache.persistent.Deque.rotate",
    "ديسك_كاش_بيرسيستينت_ديكوي_عدد": "diskcache.persistent.Deque.count",
    "ديسك_كاش_بيرسيستينت_ديكوي_فرومكاتش": "diskcache.persistent.Deque.fromcache",
    "ديسك_كاش_بيرسيستينت_ديكوي_مدّد": "diskcache.persistent.Deque.extend",
    "ديسك_كاش_بيرسيستينت_ديكوي_يكستيندليفت": "diskcache.persistent.Deque.extendleft",
    "ديسك_كاش_بيرسيستينت_فهرس": "diskcache.persistent.Index",
    "ديسك_كاش_بيرسيستينت_فهرس_اسحب": "diskcache.persistent.Index.pop",
    "ديسك_كاش_بيرسيستينت_فهرس_اسحب_عنصراً": "diskcache.persistent.Index.popitem",
    "ديسك_كاش_بيرسيستينت_فهرس_امسح": "diskcache.persistent.Index.clear",
    "ديسك_كاش_بيرسيستينت_فهرس_بوش": "diskcache.persistent.Index.push",
    "ديسك_كاش_بيرسيستينت_فهرس_بول": "diskcache.persistent.Index.pull",
    "ديسك_كاش_بيرسيستينت_فهرس_بيكيتيم": "diskcache.persistent.Index.peekitem",
    "ديسك_كاش_بيرسيستينت_فهرس_ترانساكت": "diskcache.persistent.Index.transact",
    "ديسك_كاش_بيرسيستينت_فهرس_ضبط_افتراضي": "diskcache.persistent.Index.setdefault",
    "ديسك_كاش_بيرسيستينت_فهرس_عناصر": "diskcache.persistent.Index.items",
    "ديسك_كاش_بيرسيستينت_فهرس_فرومكاتش": "diskcache.persistent.Index.fromcache",
    "ديسك_كاش_بيرسيستينت_فهرس_قيم": "diskcache.persistent.Index.values",
    "ديسك_كاش_بيرسيستينت_فهرس_مفاتيح": "diskcache.persistent.Index.keys",
    "ديسك_كاش_بيرسيستينت_فهرس_ميمويز": "diskcache.persistent.Index.memoize",
    "ديسك_كاش_ريسيبيس_R_قفل": "diskcache.recipes.RLock",
    "ديسك_كاش_ريسيبيس_R_قفل_اكوير": "diskcache.recipes.RLock.acquire",
    "ديسك_كاش_ريسيبيس_R_قفل_ريليس": "diskcache.recipes.RLock.release",
    "ديسك_كاش_ريسيبيس_افيراجير": "diskcache.recipes.Averager",
    "ديسك_كاش_ريسيبيس_افيراجير_أضف": "diskcache.recipes.Averager.add",
    "ديسك_كاش_ريسيبيس_افيراجير_اسحب": "diskcache.recipes.Averager.pop",
    "ديسك_كاش_ريسيبيس_افيراجير_جلب": "diskcache.recipes.Averager.get",
    "ديسك_كاش_ريسيبيس_بارير": "diskcache.recipes.barrier",
    "ديسك_كاش_ريسيبيس_باونديد_سيمافور": "diskcache.recipes.BoundedSemaphore",
    "ديسك_كاش_ريسيبيس_باونديد_سيمافور_اكوير": "diskcache.recipes.BoundedSemaphore.acquire",
    "ديسك_كاش_ريسيبيس_باونديد_سيمافور_ريليس": "diskcache.recipes.BoundedSemaphore.release",
    "ديسك_كاش_ريسيبيس_ثروتل": "diskcache.recipes.throttle",
    "ديسك_كاش_ريسيبيس_قفل": "diskcache.recipes.Lock",
    "ديسك_كاش_ريسيبيس_قفل_اكوير": "diskcache.recipes.Lock.acquire",
    "ديسك_كاش_ريسيبيس_قفل_ريليس": "diskcache.recipes.Lock.release",
    "ديسك_كاش_ريسيبيس_قفل_لوكيد": "diskcache.recipes.Lock.locked",
    "ديسك_كاش_ريسيبيس_ميمويز_ستامبيد": "diskcache.recipes.memoize_stampede",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة": "diskcache.fanout.FanoutCache",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_أسقط_تاج_فهرس": "diskcache.fanout.FanoutCache.drop_tag_index",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_أضف": "diskcache.fanout.FanoutCache.add",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_أغلق": "diskcache.fanout.FanoutCache.close",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_إحصاءات": "diskcache.fanout.FanoutCache.stats",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_إنشاء_تاج_فهرس": "diskcache.fanout.FanoutCache.create_tag_index",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_احذف": "diskcache.fanout.FanoutCache.delete",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_اسحب": "diskcache.fanout.FanoutCache.pop",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_اقرأ": "diskcache.fanout.FanoutCache.read",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_امسح": "diskcache.fanout.FanoutCache.clear",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_انتهاء": "diskcache.fanout.FanoutCache.expire",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_تاوتش": "diskcache.fanout.FanoutCache.touch",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_ترانساكت": "diskcache.fanout.FanoutCache.transact",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_تشيك": "diskcache.fanout.FanoutCache.check",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_جلب": "diskcache.fanout.FanoutCache.get",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_ديكر": "diskcache.fanout.FanoutCache.decr",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_ديكوي": "diskcache.fanout.FanoutCache.deque",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_ذاكرة_مؤقتة": "diskcache.fanout.FanoutCache.cache",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_ريسيت": "diskcache.fanout.FanoutCache.reset",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_ضبط": "diskcache.fanout.FanoutCache.set",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_فهرس": "diskcache.fanout.FanoutCache.index",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_فولوم": "diskcache.fanout.FanoutCache.volume",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_كول": "diskcache.fanout.FanoutCache.cull",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_ميمويز": "diskcache.fanout.FanoutCache.memoize",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_يفيكت": "diskcache.fanout.FanoutCache.evict",
    "ديسك_كاش_فاناوت_فاناوت_ذاكرة_مؤقتة_ينكر": "diskcache.fanout.FanoutCache.incr",
    "ديسك_كاش_كور_JSON_ديسك": "diskcache.core.JSONDisk",
    "ديسك_كاش_كور_JSON_ديسك_بوت": "diskcache.core.JSONDisk.put",
    "ديسك_كاش_كور_JSON_ديسك_جلب": "diskcache.core.JSONDisk.get",
    "ديسك_كاش_كور_JSON_ديسك_ستور": "diskcache.core.JSONDisk.store",
    "ديسك_كاش_كور_JSON_ديسك_فيتش": "diskcache.core.JSONDisk.fetch",
    "ديسك_كاش_كور_ارجس_إلى_مفتاح": "diskcache.core.args_to_key",
    "ديسك_كاش_كور_ديسك": "diskcache.core.Disk",
    "ديسك_كاش_كور_ديسك_احذف": "diskcache.core.Disk.remove",
    "ديسك_كاش_كور_ديسك_بوت": "diskcache.core.Disk.put",
    "ديسك_كاش_كور_ديسك_جلب": "diskcache.core.Disk.get",
    "ديسك_كاش_كور_ديسك_ستور": "diskcache.core.Disk.store",
    "ديسك_كاش_كور_ديسك_فيتش": "diskcache.core.Disk.fetch",
    "ديسك_كاش_كور_ديسك_فيلينام": "diskcache.core.Disk.filename",
    "ديسك_كاش_كور_ديسك_هاش": "diskcache.core.Disk.hash",
    "ديسك_كاش_كور_ذاكرة_مؤقتة": "diskcache.core.Cache",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_أسقط_تاج_فهرس": "diskcache.core.Cache.drop_tag_index",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_أضف": "diskcache.core.Cache.add",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_أغلق": "diskcache.core.Cache.close",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_إحصاءات": "diskcache.core.Cache.stats",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_إنشاء_تاج_فهرس": "diskcache.core.Cache.create_tag_index",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_احذف": "diskcache.core.Cache.delete",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_اسحب": "diskcache.core.Cache.pop",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_اطّلع": "diskcache.core.Cache.peek",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_اقرأ": "diskcache.core.Cache.read",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_امسح": "diskcache.core.Cache.clear",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_انتهاء": "diskcache.core.Cache.expire",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_بوش": "diskcache.core.Cache.push",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_بول": "diskcache.core.Cache.pull",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_بيكيتيم": "diskcache.core.Cache.peekitem",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_تاوتش": "diskcache.core.Cache.touch",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_ترانساكت": "diskcache.core.Cache.transact",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_تشيك": "diskcache.core.Cache.check",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_جلب": "diskcache.core.Cache.get",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_ديكر": "diskcache.core.Cache.decr",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_ريسيت": "diskcache.core.Cache.reset",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_ضبط": "diskcache.core.Cache.set",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_فولوم": "diskcache.core.Cache.volume",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_كول": "diskcache.core.Cache.cull",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_ميمويز": "diskcache.core.Cache.memoize",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_يتيركيس": "diskcache.core.Cache.iterkeys",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_يفيكت": "diskcache.core.Cache.evict",
    "ديسك_كاش_كور_ذاكرة_مؤقتة_ينكر": "diskcache.core.Cache.incr",
    "ديسك_كاش_كور_فول_اسم": "diskcache.core.full_name",
    "ديسك_كاش_كور_كونستانت": "diskcache.core.Constant",
    "ديسك_كاش_كور_مهلة": "diskcache.core.Timeout",
    "ديسك_كاش_كور_ونكنون_ملف_وارنينج": "diskcache.core.UnknownFileWarning",
    "ديسك_كاش_كور_يمبتي_دير_وارنينج": "diskcache.core.EmptyDirWarning",
}

DISKCACHE_CONSTS = {
    "ديسك_كاش_كور_MODE_NONE": "diskcache.core.MODE_NONE",
    "ديسك_كاش_كور_MODE_RAW": "diskcache.core.MODE_RAW",
    "ديسك_كاش_كور_MODE_TEXT": "diskcache.core.MODE_TEXT",
    "ديسك_كاش_كور_MODE_بيكل": "diskcache.core.MODE_PICKLE",
    "ديسك_كاش_كور_MODE_بيناري": "diskcache.core.MODE_BINARY",
    "ديسك_كاش_كور_دبنام": "diskcache.core.DBNAME",
}

IMPORT_MODULES = ['diskcache', 'diskcache.core', 'diskcache.fanout', 'diskcache.persistent', 'diskcache.recipes']
IMPORT_CHECK = r"(?<![\w.])(?:diskcache)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DISKCACHE_HELP = [
    "# diskcache - تخزين مؤقت على القرص",
]

_DISKCACHE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _diskcache_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DISKCACHE_CONSTS:
        return DISKCACHE_CONSTS[word]
    if word in DISKCACHE_FUNCS:
        return DISKCACHE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DISKCACHE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DISKCACHE_TOKEN.sub(_diskcache_replace, text)

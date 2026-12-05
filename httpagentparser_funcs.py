"""مولّد تلقائياً — مكتبة httpagentparser لـ APL.

مكتبة httpagentparser للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية httpagentparser، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTTPAGENTPARSER_FUNCS = {
    "هتباجينتبارسير_I_حشو": "httpagentparser.IPad",
    "هتباجينتبارسير_I_حشو_جلب_فيرسيون": "httpagentparser.IPad.getVersion",
    "هتباجينتبارسير_MAUI": "httpagentparser.MAUI",
    "هتباجينتبارسير_MAUI_جلب_فيرسيون": "httpagentparser.MAUI.getVersion",
    "هتباجينتبارسير_MJ_12_بوت": "httpagentparser.MJ12Bot",
    "هتباجينتبارسير_MSIE": "httpagentparser.MSIE",
    "هتباجينتبارسير_MS_يدج": "httpagentparser.MSEdge",
    "هتباجينتبارسير_OS": "httpagentparser.OS",
    "هتباجينتبارسير_UC_بروسير": "httpagentparser.UCBrowser",
    "هتباجينتبارسير_UP_بروسير": "httpagentparser.UPBrowser",
    "هتباجينتبارسير_WOS_بروسير": "httpagentparser.WOSBrowser",
    "هتباجينتبارسير_WOS_بروسير_جلب_فيرسيون": "httpagentparser.WOSBrowser.getVersion",
    "هتباجينتبارسير_ارتشيف_دوت_ورج_بوت": "httpagentparser.ArchiveDotOrgBot",
    "هتباجينتبارسير_اندرويد": "httpagentparser.Android",
    "هتباجينتبارسير_اندرويد_بروسير": "httpagentparser.AndroidBrowser",
    "هتباجينتبارسير_اندرويد_بروسير_جلب_فيرسيون": "httpagentparser.AndroidBrowser.getVersion",
    "هتباجينتبارسير_اندرويد_جلب_فيرسيون": "httpagentparser.Android.getVersion",
    "هتباجينتبارسير_بروسير": "httpagentparser.Browser",
    "هتباجينتبارسير_بروسير_NG": "httpagentparser.BrowserNG",
    "هتباجينتبارسير_بريفس": "httpagentparser.prefs",
    "هتباجينتبارسير_بلاكبيري": "httpagentparser.Blackberry",
    "هتباجينتبارسير_بلاكبيري_بليبوك": "httpagentparser.BlackberryPlaybook",
    "هتباجينتبارسير_بلاكبيري_بليبوك_جلب_فيرسيون": "httpagentparser.BlackberryPlaybook.getVersion",
    "هتباجينتبارسير_بلاكبيري_جلب_فيرسيون": "httpagentparser.Blackberry.getVersion",
    "هتباجينتبارسير_بلي_ستاتيون": "httpagentparser.PlayStation",
    "هتباجينتبارسير_بيدو_بوت": "httpagentparser.BaiduBot",
    "هتباجينتبارسير_بينج_بوت": "httpagentparser.BingBot",
    "هتباجينتبارسير_تريدينت": "httpagentparser.Trident",
    "هتباجينتبارسير_تريدينت_جلب_فيرسيون": "httpagentparser.Trident.getVersion",
    "هتباجينتبارسير_تشروم": "httpagentparser.Chrome",
    "هتباجينتبارسير_تشروم_OS": "httpagentparser.ChromeOS",
    "هتباجينتبارسير_تشروم_OS_جلب_فيرسيون": "httpagentparser.ChromeOS.getVersion",
    "هتباجينتبارسير_تشروم_جلب_فيرسيون": "httpagentparser.Chrome.getVersion",
    "هتباجينتبارسير_تشرومي_OS": "httpagentparser.ChromeiOS",
    "هتباجينتبارسير_تشروميوم_يدج": "httpagentparser.ChromiumEdge",
    "هتباجينتبارسير_تشروميوم_يدج_جلب_فيرسيون": "httpagentparser.ChromiumEdge.getVersion",
    "هتباجينتبارسير_تويتميم_بوت": "httpagentparser.TweetmemeBot",
    "هتباجينتبارسير_تويتير_بوت": "httpagentparser.TwitterBot",
    "هتباجينتبارسير_تيليجرام_بوت": "httpagentparser.TelegramBot",
    "هتباجينتبارسير_تيليكا_بروسير": "httpagentparser.TelecaBrowser",
    "هتباجينتبارسير_جاسمين": "httpagentparser.Jasmine",
    "هتباجينتبارسير_جاليون": "httpagentparser.Galeon",
    "هتباجينتبارسير_جوجل_اب_ينجين": "httpagentparser.GoogleAppEngine",
    "هتباجينتبارسير_جوجل_اب_ينجين_جلب_فيرسيون": "httpagentparser.GoogleAppEngine.getVersion",
    "هتباجينتبارسير_جوجل_ابس": "httpagentparser.GoogleApps",
    "هتباجينتبارسير_جوجل_ابس_جلب_فيرسيون": "httpagentparser.GoogleApps.getVersion",
    "هتباجينتبارسير_جوجل_بوت": "httpagentparser.GoogleBot",
    "هتباجينتبارسير_جوجل_فيد_فيتشير": "httpagentparser.GoogleFeedFetcher",
    "هتباجينتبارسير_جوجل_فيد_فيتشير_جلب_فيرسيون": "httpagentparser.GoogleFeedFetcher.getVersion",
    "هتباجينتبارسير_دوت_بوت": "httpagentparser.DotBot",
    "هتباجينتبارسير_دولفين": "httpagentparser.Dolfin",
    "هتباجينتبارسير_ديبيان": "httpagentparser.Debian",
    "هتباجينتبارسير_ديتيكت": "httpagentparser.detect",
    "هتباجينتبارسير_ديتيكتور_أساس": "httpagentparser.DetectorBase",
    "هتباجينتبارسير_ديتيكتور_أساس_تشيك_كلمات": "httpagentparser.DetectorBase.checkWords",
    "هتباجينتبارسير_ديتيكتور_أساس_جلب_فيرسيون": "httpagentparser.DetectorBase.getVersion",
    "هتباجينتبارسير_ديتيكتور_أساس_ديتيكت": "httpagentparser.DetectorBase.detect",
    "هتباجينتبارسير_ديتيكتورس_هوب": "httpagentparser.DetectorsHub",
    "هتباجينتبارسير_ديتيكتورس_هوب_ريجيستير": "httpagentparser.DetectorsHub.register",
    "هتباجينتبارسير_ديتيكتورس_هوب_ريجيستير_ديتيكتورس": "httpagentparser.DetectorsHub.registerDetectors",
    "هتباجينتبارسير_ديست": "httpagentparser.Dist",
    "هتباجينتبارسير_روجير_بوت": "httpagentparser.RogerBot",
    "هتباجينتبارسير_رونسكوب_رادار": "httpagentparser.RunscopeRadar",
    "هتباجينتبارسير_سافاري": "httpagentparser.Safari",
    "هتباجينتبارسير_سافاري_تشيك_كلمات": "httpagentparser.Safari.checkWords",
    "هتباجينتبارسير_سافاري_جلب_فيرسيون": "httpagentparser.Safari.getVersion",
    "هتباجينتبارسير_سي_مونكي": "httpagentparser.SeaMonkey",
    "هتباجينتبارسير_سيمبل_ديتيكت": "httpagentparser.simple_detect",
    "هتباجينتبارسير_سيمبل_ديتيكت_صف": "httpagentparser.simple_detect_tuple",
    "هتباجينتبارسير_سيمبيان": "httpagentparser.Symbian",
    "هتباجينتبارسير_سينسيكا_بوت": "httpagentparser.SensikaBot",
    "هتباجينتبارسير_فاسيبوك_يكستيرنال_هيت": "httpagentparser.FacebookExternalHit",
    "هتباجينتبارسير_فانتوم_JS": "httpagentparser.PhantomJS",
    "هتباجينتبارسير_فلافور": "httpagentparser.Flavor",
    "هتباجينتبارسير_فيريفوكس": "httpagentparser.Firefox",
    "هتباجينتبارسير_كونكويرور": "httpagentparser.Konqueror",
    "هتباجينتبارسير_لينكيد_ين_بوت": "httpagentparser.LinkedInBot",
    "هتباجينتبارسير_لينوكس": "httpagentparser.Linux",
    "هتباجينتبارسير_لينوكس_جلب_فيرسيون": "httpagentparser.Linux.getVersion",
    "هتباجينتبارسير_ماسينتوش": "httpagentparser.Macintosh",
    "هتباجينتبارسير_ماسينتوش_جلب_فيرسيون": "httpagentparser.Macintosh.getVersion",
    "هتباجينتبارسير_ماك_OS": "httpagentparser.MacOS",
    "هتباجينتبارسير_ماك_OS_جلب_فيرسيون": "httpagentparser.MacOS.getVersion",
    "هتباجينتبارسير_مور_بيثون_ريكويستس": "httpagentparser.more.PythonRequests",
    "هتباجينتبارسير_مور_جاكارتا_HTTP_كلينيت": "httpagentparser.more.JakartaHTTPClinet",
    "هتباجينتبارسير_نوافذ": "httpagentparser.Windows",
    "هتباجينتبارسير_نوافذ_جلب_فيرسيون": "httpagentparser.Windows.getVersion",
    "هتباجينتبارسير_نوافذ_فون": "httpagentparser.WindowsPhone",
    "هتباجينتبارسير_نوكيا_S_40": "httpagentparser.NokiaS40",
    "هتباجينتبارسير_نوكيا_S_40_جلب_فيرسيون": "httpagentparser.NokiaS40.getVersion",
    "هتباجينتبارسير_نوكيا_وفي": "httpagentparser.NokiaOvi",
    "هتباجينتبارسير_نيت_فرونت": "httpagentparser.NetFront",
    "هتباجينتبارسير_نيتسكاب": "httpagentparser.Netscape",
    "هتباجينتبارسير_نينتيندو_بروسير": "httpagentparser.NintendoBrowser",
    "هتباجينتبارسير_واحد_بروسير": "httpagentparser.OneBrowser",
    "هتباجينتبارسير_وبونتو": "httpagentparser.Ubuntu",
    "هتباجينتبارسير_وبيجو_ينتيرنيت_بروسير": "httpagentparser.ObigoInternetBrowser",
    "هتباجينتبارسير_وبيرا": "httpagentparser.Opera",
    "هتباجينتبارسير_وبيرا_جديد": "httpagentparser.OperaNew",
    "هتباجينتبارسير_وبيرا_جلب_فيرسيون": "httpagentparser.Opera.getVersion",
    "هتباجينتبارسير_وبيرا_موبيل": "httpagentparser.OperaMobile",
    "هتباجينتبارسير_وبيرا_موبيل_جلب_فيرسيون": "httpagentparser.OperaMobile.getVersion",
    "هتباجينتبارسير_وبينواف": "httpagentparser.Openwave",
    "هتباجينتبارسير_ويب_OS": "httpagentparser.WebOS",
    "هتباجينتبارسير_ويب_OS_جلب_فيرسيون": "httpagentparser.WebOS.getVersion",
    "هتباجينتبارسير_ويبشوت_بوت": "httpagentparser.WebshotBot",
    "هتباجينتبارسير_ي_OS": "httpagentparser.iOS",
    "هتباجينتبارسير_ي_فون": "httpagentparser.iPhone",
    "هتباجينتبارسير_ي_فون_جلب_فيرسيون": "httpagentparser.iPhone.getVersion",
    "هتباجينتبارسير_يا_بروسير": "httpagentparser.YaBrowser",
    "هتباجينتبارسير_يا_بروسير_جلب_فيرسيون": "httpagentparser.YaBrowser.getVersion",
    "هتباجينتبارسير_يانديكس_بوت": "httpagentparser.YandexBot",
    "هتباجينتبارسير_يانديكس_بوت_جلب_فيرسيون": "httpagentparser.YandexBot.getVersion",
    "هتباجينتبارسير_ياوداو_بوت": "httpagentparser.YoudaoBot",
    "هتباجينتبارسير_ياوداو_بوت_يماج": "httpagentparser.YoudaoBotImage",
    "هتباجينتبارسير_يسوب_بوت": "httpagentparser.YesupBot",
}

HTTPAGENTPARSER_CONSTS = {
    "هتباجينتبارسير_ونكنون_OS_NAME": "httpagentparser.UNKNOWN_OS_NAME",
    "هتباجينتبارسير_ونكنون_بروسير_NAME": "httpagentparser.UNKNOWN_BROWSER_NAME",
}

IMPORT_MODULES = ['httpagentparser', 'httpagentparser.more']
IMPORT_CHECK = r"(?<![\w.])(?:httpagentparser)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTTPAGENTPARSER_HELP = [
    "# httpagentparser - مكتبة httpagentparser للغة APL",
]

_HTTPAGENTPARSER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _httpagentparser_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTTPAGENTPARSER_CONSTS:
        return HTTPAGENTPARSER_CONSTS[word]
    if word in HTTPAGENTPARSER_FUNCS:
        return HTTPAGENTPARSER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTTPAGENTPARSER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTTPAGENTPARSER_TOKEN.sub(_httpagentparser_replace, text)

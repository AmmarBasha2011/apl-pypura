"""مولّد تلقائياً — مكتبة pypura لـ APL.

مكتبة pypura للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pypura، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYPURA_FUNCS = {
    "بيبورا_بورا_بورا": "pypura.pura.Pura",
    "بيبورا_بورا_بورا_إيقاف_كل": "pypura.pura.Pura.stop_all",
    "بيبورا_بورا_بورا_اوثينتيكات": "pypura.pura.Pura.authenticate",
    "بيبورا_بورا_بورا_جلب_اوث": "pypura.pura.Pura.get_auth",
    "بيبورا_بورا_بورا_جلب_توكينس": "pypura.pura.Pura.get_tokens",
    "بيبورا_بورا_بورا_جلب_ديفيسيس": "pypura.pura.Pura.get_devices",
    "بيبورا_بورا_بورا_جلب_فراجرانك": "pypura.pura.Pura.get_fragrance",
    "بيبورا_بورا_بورا_جلب_لاتيست_فيرموار_ديتيلس": "pypura.pura.Pura.get_latest_firmware_details",
    "بيبورا_بورا_بورا_جلب_وسير": "pypura.pura.Pura.get_user",
    "بيبورا_بورا_بورا_ريكويست_وتا_حدّث": "pypura.pura.Pura.request_ota_update",
    "بيبورا_بورا_بورا_سوبسكريب_فور_وبداتيس": "pypura.pura.Pura.subscribe_for_updates",
    "بيبورا_بورا_بورا_سيند_كار_يفينتس": "pypura.pura.Pura.send_car_events",
    "بيبورا_بورا_بورا_ضبط_امبينت_نمط": "pypura.pura.Pura.set_ambient_mode",
    "بيبورا_بورا_بورا_ضبط_اوي_نمط": "pypura.pura.Pura.set_away_mode",
    "بيبورا_بورا_بورا_ضبط_تيمير": "pypura.pura.Pura.set_timer",
    "بيبورا_بورا_بورا_ضبط_دائماً_عند": "pypura.pura.Pura.set_always_on",
    "بيبورا_بورا_بورا_ضبط_ديفوسيون_نمط": "pypura.pura.Pura.set_diffusion_mode",
    "بيبورا_بورا_بورا_ضبط_نيغتليغت": "pypura.pura.Pura.set_nightlight",
    "بيبورا_بورا_بورا_ضبط_ينتينسيتي": "pypura.pura.Pura.set_intensity",
    "بيبورا_بورا_بورا_لوجاوت": "pypura.pura.Pura.logout",
    "بيبورا_كار_بل_اقرأ_كار_ستاتوس": "pypura.car_ble.read_car_status",
    "بيبورا_كار_بل_بورا_كار_ستاتوس": "pypura.car_ble.PuraCarStatus",
    "بيبورا_كار_بل_بورا_كار_كلينت": "pypura.car_ble.PuraCarClient",
    "بيبورا_كار_بل_بورا_كار_كلينت_اقرأ_ستاتوس": "pypura.car_ble.PuraCarClient.read_status",
    "بيبورا_كار_بل_بورا_كار_كلينت_بدء": "pypura.car_ble.PuraCarClient.start",
    "بيبورا_كار_بل_بورا_كار_كلينت_ريكويست": "pypura.car_ble.PuraCarClient.request",
    "بيبورا_كار_بل_بورا_كار_كوماند_خطأ": "pypura.car_ble.PuraCarCommandError",
    "بيبورا_كار_بل_كار_تشانج_يفينتس": "pypura.car_ble.car_change_events",
    "بيبورا_كار_بل_كار_ستاتوس_يفينتس": "pypura.car_ble.car_status_events",
    "بيبورا_كار_بل_كلاود_فراجرانك_كود": "pypura.car_ble.cloud_fragrance_code",
    "بيبورا_وتيلس_بارس_ينتينسيتي": "pypura.utils.parse_intensity",
    "بيبورا_وتيلس_جلب_ديفيك_اسم": "pypura.utils.get_device_name",
    "بيبورا_وتيلس_جلب_فراجرانك_اسم": "pypura.utils.get_fragrance_name",
    "بيبورا_وتيلس_جلب_فراجرانك_رونتيم": "pypura.utils.get_fragrance_runtime",
    "بيبورا_وتيلس_جلب_فراجرانك_ريمينينج": "pypura.utils.get_fragrance_remaining",
    "بيبورا_وتيلس_جلب_موديل_اسم": "pypura.utils.get_model_name",
    "بيبورا_وتيلس_ديج": "pypura.utils.dig",
    "بيبورا_وتيلس_ديكود": "pypura.utils.decode",
    "بيبورا_وتيلس_ريداكت_يد": "pypura.utils.redact_id",
    "بيبورا_وتيلس_ريداكت_يدس": "pypura.utils.redact_ids",
    "بيبورا_وتيلس_ميرج_ويبسوكيت_حدّث": "pypura.utils.merge_websocket_update",
    "بيبورا_وتيلس_يملك_فراجرانك": "pypura.utils.has_fragrance",
    "بيبورا_وس_سوبسكريبير_ويب_سوكيت_سوبسكريبير": "pypura.ws_subscriber.WebSocketSubscriber",
    "بيبورا_وس_سوبسكريبير_ويب_سوكيت_سوبسكريبير_إيقاف": "pypura.ws_subscriber.WebSocketSubscriber.stop",
    "بيبورا_وس_سوبسكريبير_ويب_سوكيت_سوبسكريبير_بدء": "pypura.ws_subscriber.WebSocketSubscriber.start",
    "بيبورا_وس_سوبسكريبير_ويب_سوكيت_سوبسكريبير_كونيكت": "pypura.ws_subscriber.WebSocketSubscriber.connect",
    "بيبورا_يكسيبتيونس_بورا_ابي_استثناء": "pypura.exceptions.PuraApiException",
    "بيبورا_يكسيبتيونس_بورا_اوثينتيكاتيون_خطأ": "pypura.exceptions.PuraAuthenticationError",
    "بيبورا_يكسيبتيونس_بورا_بلويتوث_خطأ": "pypura.exceptions.PuraBluetoothError",
}

PYPURA_CONSTS = {
    "بيبورا_بورا_BASE_URL": "pypura.pura.BASE_URL",
    "بيبورا_بورا_USER_POOL_ID": "pypura.pura.USER_POOL_ID",
    "بيبورا_بورا_كلينت_ID": "pypura.pura.CLIENT_ID",
    "بيبورا_كار_بل_CAR_سيرفيك_UUID": "pypura.car_ble.CAR_SERVICE_UUID",
    "بيبورا_كار_بل_GET_باتيري_LEVEL": "pypura.car_ble.GET_BATTERY_LEVEL",
    "بيبورا_كار_بل_GET_ديفيك_ديتيلس": "pypura.car_ble.GET_DEVICE_DETAILS",
    "بيبورا_كار_بل_GET_فراجرانك_ديتيلس": "pypura.car_ble.GET_FRAGRANCE_DETAILS",
    "بيبورا_كار_بل_GET_فراجرانك_ينتينسيتي": "pypura.car_ble.GET_FRAGRANCE_INTENSITY",
    "بيبورا_كار_بل_GET_كارتريدج_ID": "pypura.car_ble.GET_CARTRIDGE_ID",
    "بيبورا_كار_بل_ريسبونس_UUID": "pypura.car_ble.RESPONSE_UUID",
    "بيبورا_كار_بل_فاكتوري_TEST_فراجرانك": "pypura.car_ble.FACTORY_TEST_FRAGRANCE",
    "بيبورا_كار_بل_كوماند_UUID": "pypura.car_ble.COMMAND_UUID",
    "بيبورا_كار_بل_كوماند_مهلة": "pypura.car_ble.COMMAND_TIMEOUT",
    "بيبورا_كار_بل_ونريدابل_فراجرانك": "pypura.car_ble.UNREADABLE_FRAGRANCE",
    "بيبورا_كار_بل_ونكنون_فراجرانك_CODE": "pypura.car_ble.UNKNOWN_FRAGRANCE_CODE",
    "بيبورا_كونست_USER_POOL_ID": "pypura.const.USER_POOL_ID",
    "بيبورا_كونست_كلينت_ID": "pypura.const.CLIENT_ID",
    "بيبورا_وتيلس_EVENT_أدرج": "pypura.utils.EVENT_INSERT",
    "بيبورا_وتيلس_EVENT_احذف": "pypura.utils.EVENT_REMOVE",
    "بيبورا_وتيلس_EVENT_موديفي": "pypura.utils.EVENT_MODIFY",
    "بيبورا_وتيلس_ريكورد_TYPE_TIMER": "pypura.utils.RECORD_TYPE_TIMER",
    "بيبورا_وتيلس_ريكورد_TYPE_ديفيك": "pypura.utils.RECORD_TYPE_DEVICE",
    "بيبورا_وتيلس_ريكورد_TYPE_ستشيدول": "pypura.utils.RECORD_TYPE_SCHEDULE",
    "بيبورا_وتيلس_ينكودينج": "pypura.utils.ENCODING",
    "بيبورا_وس_سوبسكريبير_ويبسوكيت_URL": "pypura.ws_subscriber.WEBSOCKET_URL",
}

IMPORT_MODULES = ['pypura', 'pypura.car_ble', 'pypura.const', 'pypura.exceptions', 'pypura.pura', 'pypura.utils', 'pypura.ws_subscriber']
IMPORT_CHECK = r"(?<![\w.])(?:pypura)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYPURA_HELP = [
    "# pypura - مكتبة pypura للغة APL",
]

_PYPURA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pypura_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYPURA_CONSTS:
        return PYPURA_CONSTS[word]
    if word in PYPURA_FUNCS:
        return PYPURA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYPURA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYPURA_TOKEN.sub(_pypura_replace, text)

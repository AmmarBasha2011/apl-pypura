# مكتبة pypura للغة APL

مكتبة pypura للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pypura`.

## التثبيت

```
عمار مكتبة تحميل pypura
```

أو من داخل مشروعك:

```apl
استورد pypura
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pypura`، فلازم تكون متسطبة:

```
pip install pypura
```

## الكلمات اللي بتضيفها

**74 عنصراً عربياً** (الدوال: 49، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيبورا_بورا_بورا` | `pypura.pura.Pura` | دالة |
| `بيبورا_بورا_بورا_إيقاف_كل` | `pypura.pura.Pura.stop_all` | دالة |
| `بيبورا_بورا_بورا_اوثينتيكات` | `pypura.pura.Pura.authenticate` | دالة |
| `بيبورا_بورا_بورا_جلب_اوث` | `pypura.pura.Pura.get_auth` | دالة |
| `بيبورا_بورا_بورا_جلب_توكينس` | `pypura.pura.Pura.get_tokens` | دالة |
| `بيبورا_بورا_بورا_جلب_ديفيسيس` | `pypura.pura.Pura.get_devices` | دالة |
| `بيبورا_بورا_بورا_جلب_فراجرانك` | `pypura.pura.Pura.get_fragrance` | دالة |
| `بيبورا_بورا_بورا_جلب_لاتيست_فيرموار_ديتيلس` | `pypura.pura.Pura.get_latest_firmware_details` | دالة |
| `بيبورا_بورا_بورا_جلب_وسير` | `pypura.pura.Pura.get_user` | دالة |
| `بيبورا_بورا_بورا_ريكويست_وتا_حدّث` | `pypura.pura.Pura.request_ota_update` | دالة |
| `بيبورا_بورا_بورا_سوبسكريب_فور_وبداتيس` | `pypura.pura.Pura.subscribe_for_updates` | دالة |
| `بيبورا_بورا_بورا_سيند_كار_يفينتس` | `pypura.pura.Pura.send_car_events` | دالة |
| `بيبورا_بورا_بورا_ضبط_امبينت_نمط` | `pypura.pura.Pura.set_ambient_mode` | دالة |
| `بيبورا_بورا_بورا_ضبط_اوي_نمط` | `pypura.pura.Pura.set_away_mode` | دالة |
| `بيبورا_بورا_بورا_ضبط_تيمير` | `pypura.pura.Pura.set_timer` | دالة |
| `بيبورا_بورا_بورا_ضبط_دائماً_عند` | `pypura.pura.Pura.set_always_on` | دالة |
| `بيبورا_بورا_بورا_ضبط_ديفوسيون_نمط` | `pypura.pura.Pura.set_diffusion_mode` | دالة |
| `بيبورا_بورا_بورا_ضبط_نيغتليغت` | `pypura.pura.Pura.set_nightlight` | دالة |
| `بيبورا_بورا_بورا_ضبط_ينتينسيتي` | `pypura.pura.Pura.set_intensity` | دالة |
| `بيبورا_بورا_بورا_لوجاوت` | `pypura.pura.Pura.logout` | دالة |
| `بيبورا_كار_بل_اقرأ_كار_ستاتوس` | `pypura.car_ble.read_car_status` | دالة |
| `بيبورا_كار_بل_بورا_كار_ستاتوس` | `pypura.car_ble.PuraCarStatus` | دالة |
| `بيبورا_كار_بل_بورا_كار_كلينت` | `pypura.car_ble.PuraCarClient` | دالة |
| `بيبورا_كار_بل_بورا_كار_كلينت_اقرأ_ستاتوس` | `pypura.car_ble.PuraCarClient.read_status` | دالة |
| `بيبورا_كار_بل_بورا_كار_كلينت_بدء` | `pypura.car_ble.PuraCarClient.start` | دالة |
| `بيبورا_كار_بل_بورا_كار_كلينت_ريكويست` | `pypura.car_ble.PuraCarClient.request` | دالة |
| `بيبورا_كار_بل_بورا_كار_كوماند_خطأ` | `pypura.car_ble.PuraCarCommandError` | دالة |
| `بيبورا_كار_بل_كار_تشانج_يفينتس` | `pypura.car_ble.car_change_events` | دالة |
| `بيبورا_كار_بل_كار_ستاتوس_يفينتس` | `pypura.car_ble.car_status_events` | دالة |
| `بيبورا_كار_بل_كلاود_فراجرانك_كود` | `pypura.car_ble.cloud_fragrance_code` | دالة |
| `بيبورا_وتيلس_بارس_ينتينسيتي` | `pypura.utils.parse_intensity` | دالة |
| `بيبورا_وتيلس_جلب_ديفيك_اسم` | `pypura.utils.get_device_name` | دالة |
| `بيبورا_وتيلس_جلب_فراجرانك_اسم` | `pypura.utils.get_fragrance_name` | دالة |
| `بيبورا_وتيلس_جلب_فراجرانك_رونتيم` | `pypura.utils.get_fragrance_runtime` | دالة |
| `بيبورا_وتيلس_جلب_فراجرانك_ريمينينج` | `pypura.utils.get_fragrance_remaining` | دالة |
| `بيبورا_وتيلس_جلب_موديل_اسم` | `pypura.utils.get_model_name` | دالة |
| `بيبورا_وتيلس_ديج` | `pypura.utils.dig` | دالة |
| `بيبورا_وتيلس_ديكود` | `pypura.utils.decode` | دالة |
| `بيبورا_وتيلس_ريداكت_يد` | `pypura.utils.redact_id` | دالة |
| `بيبورا_وتيلس_ريداكت_يدس` | `pypura.utils.redact_ids` | دالة |
| `بيبورا_وتيلس_ميرج_ويبسوكيت_حدّث` | `pypura.utils.merge_websocket_update` | دالة |
| `بيبورا_وتيلس_يملك_فراجرانك` | `pypura.utils.has_fragrance` | دالة |
| `بيبورا_وس_سوبسكريبير_ويب_سوكيت_سوبسكريبير` | `pypura.ws_subscriber.WebSocketSubscriber` | دالة |
| `بيبورا_وس_سوبسكريبير_ويب_سوكيت_سوبسكريبير_إيقاف` | `pypura.ws_subscriber.WebSocketSubscriber.stop` | دالة |
| `بيبورا_وس_سوبسكريبير_ويب_سوكيت_سوبسكريبير_بدء` | `pypura.ws_subscriber.WebSocketSubscriber.start` | دالة |
| `بيبورا_وس_سوبسكريبير_ويب_سوكيت_سوبسكريبير_كونيكت` | `pypura.ws_subscriber.WebSocketSubscriber.connect` | دالة |
| `بيبورا_يكسيبتيونس_بورا_ابي_استثناء` | `pypura.exceptions.PuraApiException` | دالة |
| `بيبورا_يكسيبتيونس_بورا_اوثينتيكاتيون_خطأ` | `pypura.exceptions.PuraAuthenticationError` | دالة |
| `بيبورا_يكسيبتيونس_بورا_بلويتوث_خطأ` | `pypura.exceptions.PuraBluetoothError` | دالة |
| `بيبورا_بورا_BASE_URL` | `pypura.pura.BASE_URL` | ثابت |
| `بيبورا_بورا_USER_POOL_ID` | `pypura.pura.USER_POOL_ID` | ثابت |
| `بيبورا_بورا_كلينت_ID` | `pypura.pura.CLIENT_ID` | ثابت |
| `بيبورا_كار_بل_CAR_سيرفيك_UUID` | `pypura.car_ble.CAR_SERVICE_UUID` | ثابت |
| `بيبورا_كار_بل_GET_باتيري_LEVEL` | `pypura.car_ble.GET_BATTERY_LEVEL` | ثابت |
| `بيبورا_كار_بل_GET_ديفيك_ديتيلس` | `pypura.car_ble.GET_DEVICE_DETAILS` | ثابت |
| `بيبورا_كار_بل_GET_فراجرانك_ديتيلس` | `pypura.car_ble.GET_FRAGRANCE_DETAILS` | ثابت |
| `بيبورا_كار_بل_GET_فراجرانك_ينتينسيتي` | `pypura.car_ble.GET_FRAGRANCE_INTENSITY` | ثابت |
| `بيبورا_كار_بل_GET_كارتريدج_ID` | `pypura.car_ble.GET_CARTRIDGE_ID` | ثابت |
| `بيبورا_كار_بل_ريسبونس_UUID` | `pypura.car_ble.RESPONSE_UUID` | ثابت |
| `بيبورا_كار_بل_فاكتوري_TEST_فراجرانك` | `pypura.car_ble.FACTORY_TEST_FRAGRANCE` | ثابت |
| `بيبورا_كار_بل_كوماند_UUID` | `pypura.car_ble.COMMAND_UUID` | ثابت |
| `بيبورا_كار_بل_كوماند_مهلة` | `pypura.car_ble.COMMAND_TIMEOUT` | ثابت |
| `بيبورا_كار_بل_ونريدابل_فراجرانك` | `pypura.car_ble.UNREADABLE_FRAGRANCE` | ثابت |
| `بيبورا_كار_بل_ونكنون_فراجرانك_CODE` | `pypura.car_ble.UNKNOWN_FRAGRANCE_CODE` | ثابت |
| `بيبورا_كونست_USER_POOL_ID` | `pypura.const.USER_POOL_ID` | ثابت |
| `بيبورا_كونست_كلينت_ID` | `pypura.const.CLIENT_ID` | ثابت |
| `بيبورا_وتيلس_EVENT_أدرج` | `pypura.utils.EVENT_INSERT` | ثابت |
| `بيبورا_وتيلس_EVENT_احذف` | `pypura.utils.EVENT_REMOVE` | ثابت |
| `بيبورا_وتيلس_EVENT_موديفي` | `pypura.utils.EVENT_MODIFY` | ثابت |
| `بيبورا_وتيلس_ريكورد_TYPE_TIMER` | `pypura.utils.RECORD_TYPE_TIMER` | ثابت |
| `بيبورا_وتيلس_ريكورد_TYPE_ديفيك` | `pypura.utils.RECORD_TYPE_DEVICE` | ثابت |
| `بيبورا_وتيلس_ريكورد_TYPE_ستشيدول` | `pypura.utils.RECORD_TYPE_SCHEDULE` | ثابت |
| `بيبورا_وتيلس_ينكودينج` | `pypura.utils.ENCODING` | ثابت |
| `بيبورا_وس_سوبسكريبير_ويبسوكيت_URL` | `pypura.ws_subscriber.WEBSOCKET_URL` | ثابت |

Last updated: 2026-12-06

# مكتبة pure_protobuf للغة APL

مكتبة pure_protobuf للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pure_protobuf`.

## التثبيت

```
عمار مكتبة تحميل pure_protobuf
```

أو من داخل مشروعك:

```apl
استورد pure_protobuf
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pure_protobuf`، فلازم تكون متسطبة:

```
pip install pure-protobuf
```

## الكلمات اللي بتضيفها

**83 عنصراً عربياً** (الدوال: 72، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بور_بروتوبوف_انوتاتيونس_فيلد` | `pure_protobuf.annotations.Field` | دالة |
| `بور_بروتوبوف_ديسكريبتورس_ريكورد_ريكورد_ديسكريبتور` | `pure_protobuf.descriptors.record.RecordDescriptor` | دالة |
| `بور_بروتوبوف_ميساج_أساس_ميساج` | `pure_protobuf.message.BaseMessage` | دالة |
| `بور_بروتوبوف_ميساج_أساس_ميساج_اقرأ_فروم` | `pure_protobuf.message.BaseMessage.read_from` | دالة |
| `بور_بروتوبوف_ميساج_أساس_ميساج_اكتب_إلى` | `pure_protobuf.message.BaseMessage.write_to` | دالة |
| `بور_بروتوبوف_ميساج_أساس_ميساج_دومبس` | `pure_protobuf.message.BaseMessage.dumps` | دالة |
| `بور_بروتوبوف_ميساج_أساس_ميساج_لودس` | `pure_protobuf.message.BaseMessage.loads` | دالة |
| `بور_بروتوبوف_هيلبيرس_تاريخ_ووقت_قسّم_ثوانٍ` | `pure_protobuf.helpers.datetime.split_seconds` | دالة |
| `بور_بروتوبوف_هيلبيرس_تاريخ_ووقت_ونسبليت_ثوانٍ` | `pure_protobuf.helpers.datetime.unsplit_seconds` | دالة |
| `بور_بروتوبوف_هيلبيرس_يتيرتولس_اقرأ_رد_نداء` | `pure_protobuf.helpers.itertools.ReadCallback` | دالة |
| `بور_بروتوبوف_هيلبيرس_يو_اقرأ_بيت_تشيكيد` | `pure_protobuf.helpers.io.read_byte_checked` | دالة |
| `بور_بروتوبوف_هيلبيرس_يو_اقرأ_تشيكيد` | `pure_protobuf.helpers.io.read_checked` | دالة |
| `بور_بروتوبوف_واحد_من_واحد_من` | `pure_protobuf.one_of.OneOf` | دالة |
| `بور_بروتوبوف_واحد_من_واحد_من_وهيتش_واحد_من_جيتير` | `pure_protobuf.one_of.OneOf.which_one_of_getter` | دالة |
| `بور_بروتوبوف_ويل_كنون_أي` | `pure_protobuf.well_known.Any_` | دالة |
| `بور_بروتوبوف_ويل_كنون_أي_فروم_ميساج` | `pure_protobuf.well_known.Any_.from_message` | دالة |
| `بور_بروتوبوف_ويل_كنون_أي_ينتو_ميساج` | `pure_protobuf.well_known.Any_.into_message` | دالة |
| `بور_بروتوبوف_ويل_كنون_تيميستامب` | `pure_protobuf.well_known.Timestamp` | دالة |
| `بور_بروتوبوف_ويل_كنون_تيميستامب_فروم_تاريخ_ووقت` | `pure_protobuf.well_known.Timestamp.from_datetime` | دالة |
| `بور_بروتوبوف_ويل_كنون_تيميستامب_ينتو_تاريخ_ووقت` | `pure_protobuf.well_known.Timestamp.into_datetime` | دالة |
| `بور_بروتوبوف_ويل_كنون_دوراتيون` | `pure_protobuf.well_known.Duration` | دالة |
| `بور_بروتوبوف_ويل_كنون_دوراتيون_فروم_فرق_زمني` | `pure_protobuf.well_known.Duration.from_timedelta` | دالة |
| `بور_بروتوبوف_ويل_كنون_دوراتيون_ينتو_فرق_زمني` | `pure_protobuf.well_known.Duration.into_timedelta` | دالة |
| `بور_بروتوبوف_يكسيبتيونس_بروتوبوف_قيمة_خطأ` | `pure_protobuf.exceptions.ProtobufValueError` | دالة |
| `بور_بروتوبوف_يكسيبتيونس_بروتوبوف_نوع_خطأ` | `pure_protobuf.exceptions.ProtobufTypeError` | دالة |
| `بور_بروتوبوف_يكسيبتيونس_ونسوبورتيد_انوتاتيون_خطأ` | `pure_protobuf.exceptions.UnsupportedAnnotationError` | دالة |
| `بور_بروتوبوف_يكسيبتيونس_ونيكسبيكتيد_وير_نوع_خطأ` | `pure_protobuf.exceptions.UnexpectedWireTypeError` | دالة |
| `بور_بروتوبوف_يكسيبتيونس_ينكوريكت_انوتاتيون_خطأ` | `pure_protobuf.exceptions.IncorrectAnnotationError` | دالة |
| `بور_بروتوبوف_يكسيبتيونس_ينكوريكت_قيمة_خطأ` | `pure_protobuf.exceptions.IncorrectValueError` | دالة |
| `بور_بروتوبوف_يكسيبتيونس_ينكوريكت_وير_نوع_خطأ` | `pure_protobuf.exceptions.IncorrectWireTypeError` | دالة |
| `بور_بروتوبوف_ينتيرفاسيس_اقرأ_اقرأ` | `pure_protobuf.interfaces.read.Read` | دالة |
| `بور_بروتوبوف_ينتيرفاسيس_اقرأ_اقرأ_تيبيد` | `pure_protobuf.interfaces.read.ReadTyped` | دالة |
| `بور_بروتوبوف_ينتيرفاسيس_اقرأ_اقرأ_سينجولار` | `pure_protobuf.interfaces.read.ReadSingular` | دالة |
| `بور_بروتوبوف_ينتيرفاسيس_اكتب_اكتب` | `pure_protobuf.interfaces.write.Write` | دالة |
| `بور_بروتوبوف_ينتيرفاسيس_راكم_راكم` | `pure_protobuf.interfaces.accumulate.Accumulate` | دالة |
| `بور_بروتوبوف_ينتيرفاسيس_ميرج_ميرج` | `pure_protobuf.interfaces.merge.Merge` | دالة |
| `بور_بروتوبوف_يو_بايتات_اقرأ_بايتات` | `pure_protobuf.io.bytes_.ReadBytes` | دالة |
| `بور_بروتوبوف_يو_بايتات_اقرأ_نص` | `pure_protobuf.io.bytes_.ReadString` | دالة |
| `بور_بروتوبوف_يو_بايتات_اكتب_بايتات` | `pure_protobuf.io.bytes_.WriteBytes` | دالة |
| `بور_بروتوبوف_يو_بايتات_اكتب_نص` | `pure_protobuf.io.bytes_.WriteString` | دالة |
| `بور_بروتوبوف_يو_بايتات_سكيب_بايتات` | `pure_protobuf.io.bytes_.SkipBytes` | دالة |
| `بور_بروتوبوف_يو_تاج_تاج` | `pure_protobuf.io.tag.Tag` | دالة |
| `بور_بروتوبوف_يو_تاج_تاج_اقرأ_فروم` | `pure_protobuf.io.tag.Tag.read_from` | دالة |
| `بور_بروتوبوف_يو_تاج_تاج_اكتب_إلى` | `pure_protobuf.io.tag.Tag.write_to` | دالة |
| `بور_بروتوبوف_يو_تاج_تاج_ينكود` | `pure_protobuf.io.tag.Tag.encode` | دالة |
| `بور_بروتوبوف_يو_ثابت_32_سكيب_ثابت_32` | `pure_protobuf.io.fixed32.SkipFixed32` | دالة |
| `بور_بروتوبوف_يو_ثابت_64_سكيب_ثابت_64` | `pure_protobuf.io.fixed64.SkipFixed64` | دالة |
| `بور_بروتوبوف_يو_ستروكت_اقرأ_ستروكت` | `pure_protobuf.io.struct_.ReadStruct` | دالة |
| `بور_بروتوبوف_يو_ستروكت_اكتب_ستروكت` | `pure_protobuf.io.struct_.WriteStruct` | دالة |
| `بور_بروتوبوف_يو_فارينت_اقرأ_توس_كومبليمينت_فارينت` | `pure_protobuf.io.varint.ReadTwosComplimentVarint` | دالة |
| `بور_بروتوبوف_يو_فارينت_اقرأ_زيج_زاج_فارينت` | `pure_protobuf.io.varint.ReadZigZagVarint` | دالة |
| `بور_بروتوبوف_يو_فارينت_اقرأ_منطقي` | `pure_protobuf.io.varint.ReadBool` | دالة |
| `بور_بروتوبوف_يو_فارينت_اقرأ_ونسيجنيد_فارينت` | `pure_protobuf.io.varint.ReadUnsignedVarint` | دالة |
| `بور_بروتوبوف_يو_فارينت_اقرأ_ينوم` | `pure_protobuf.io.varint.ReadEnum` | دالة |
| `بور_بروتوبوف_يو_فارينت_اكتب_توس_كومبليمينت_فارينت` | `pure_protobuf.io.varint.WriteTwosComplimentVarint` | دالة |
| `بور_بروتوبوف_يو_فارينت_اكتب_زيج_زاج_فارينت` | `pure_protobuf.io.varint.WriteZigZagVarint` | دالة |
| `بور_بروتوبوف_يو_فارينت_اكتب_منطقي` | `pure_protobuf.io.varint.WriteBool` | دالة |
| `بور_بروتوبوف_يو_فارينت_اكتب_ونسيجنيد_فارينت` | `pure_protobuf.io.varint.WriteUnsignedVarint` | دالة |
| `بور_بروتوبوف_يو_فارينت_اكتب_ينوم` | `pure_protobuf.io.varint.WriteEnum` | دالة |
| `بور_بروتوبوف_يو_فارينت_سكيب_فارينت` | `pure_protobuf.io.varint.SkipVarint` | دالة |
| `بور_بروتوبوف_يو_ورابيرس_إلى_بايتات` | `pure_protobuf.io.wrappers.to_bytes` | دالة |
| `بور_بروتوبوف_يو_ورابيرس_اقرأ_ريبيتيد` | `pure_protobuf.io.wrappers.ReadRepeated` | دالة |
| `بور_بروتوبوف_يو_ورابيرس_اقرأ_ستريكتلي_تيبيد` | `pure_protobuf.io.wrappers.ReadStrictlyTyped` | دالة |
| `بور_بروتوبوف_يو_ورابيرس_اقرأ_طول_ديليميتيد` | `pure_protobuf.io.wrappers.ReadLengthDelimited` | دالة |
| `بور_بروتوبوف_يو_ورابيرس_اقرأ_ميب_باكيد` | `pure_protobuf.io.wrappers.ReadMaybePacked` | دالة |
| `بور_بروتوبوف_يو_ورابيرس_اكتب_تاجيد` | `pure_protobuf.io.wrappers.WriteTagged` | دالة |
| `بور_بروتوبوف_يو_ورابيرس_اكتب_ريبيتيد` | `pure_protobuf.io.wrappers.WriteRepeated` | دالة |
| `بور_بروتوبوف_يو_ورابيرس_اكتب_طول_ديليميتيد` | `pure_protobuf.io.wrappers.WriteLengthDelimited` | دالة |
| `بور_بروتوبوف_يو_ورابيرس_اكتب_وبتيونال` | `pure_protobuf.io.wrappers.WriteOptional` | دالة |
| `بور_بروتوبوف_يو_ورل_اقرأ_ورل` | `pure_protobuf.io.url.ReadUrl` | دالة |
| `بور_بروتوبوف_يو_ورل_اكتب_ورل` | `pure_protobuf.io.url.WriteUrl` | دالة |
| `بور_بروتوبوف_يو_وير_نوع_وير_نوع` | `pure_protobuf.io.wire_type.WireType` | دالة |
| `بور_بروتوبوف_انوتاتيونس_TYPE_تشيكينج` | `pure_protobuf.annotations.TYPE_CHECKING` | ثابت |
| `بور_بروتوبوف_ديسكريبتورس_ريكورد_TYPE_تشيكينج` | `pure_protobuf.descriptors.record.TYPE_CHECKING` | ثابت |
| `بور_بروتوبوف_يو_بايتات_SEEK_CUR` | `pure_protobuf.io.bytes_.SEEK_CUR` | ثابت |
| `بور_بروتوبوف_يو_ثابت_32_SEEK_CUR` | `pure_protobuf.io.fixed32.SEEK_CUR` | ثابت |
| `بور_بروتوبوف_يو_ثابت_64_SEEK_CUR` | `pure_protobuf.io.fixed64.SEEK_CUR` | ثابت |
| `بور_بروتوبوف_يو_وير_نوع_وير_نوع_I32` | `pure_protobuf.io.wire_type.WireType.I32` | ثابت |
| `بور_بروتوبوف_يو_وير_نوع_وير_نوع_I64` | `pure_protobuf.io.wire_type.WireType.I64` | ثابت |
| `بور_بروتوبوف_يو_وير_نوع_وير_نوع_LEN` | `pure_protobuf.io.wire_type.WireType.LEN` | ثابت |
| `بور_بروتوبوف_يو_وير_نوع_وير_نوع_سجراوب` | `pure_protobuf.io.wire_type.WireType.SGROUP` | ثابت |
| `بور_بروتوبوف_يو_وير_نوع_وير_نوع_فارينت` | `pure_protobuf.io.wire_type.WireType.VARINT` | ثابت |
| `بور_بروتوبوف_يو_وير_نوع_وير_نوع_يجراوب` | `pure_protobuf.io.wire_type.WireType.EGROUP` | ثابت |

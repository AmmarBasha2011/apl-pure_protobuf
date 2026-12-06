"""مولّد تلقائياً — مكتبة pure_protobuf لـ APL.

مكتبة pure_protobuf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pure_protobuf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PURE_PROTOBUF_FUNCS = {
    "بور_بروتوبوف_انوتاتيونس_فيلد": "pure_protobuf.annotations.Field",
    "بور_بروتوبوف_ديسكريبتورس_ريكورد_ريكورد_ديسكريبتور": "pure_protobuf.descriptors.record.RecordDescriptor",
    "بور_بروتوبوف_ميساج_أساس_ميساج": "pure_protobuf.message.BaseMessage",
    "بور_بروتوبوف_ميساج_أساس_ميساج_اقرأ_فروم": "pure_protobuf.message.BaseMessage.read_from",
    "بور_بروتوبوف_ميساج_أساس_ميساج_اكتب_إلى": "pure_protobuf.message.BaseMessage.write_to",
    "بور_بروتوبوف_ميساج_أساس_ميساج_دومبس": "pure_protobuf.message.BaseMessage.dumps",
    "بور_بروتوبوف_ميساج_أساس_ميساج_لودس": "pure_protobuf.message.BaseMessage.loads",
    "بور_بروتوبوف_هيلبيرس_تاريخ_ووقت_قسّم_ثوانٍ": "pure_protobuf.helpers.datetime.split_seconds",
    "بور_بروتوبوف_هيلبيرس_تاريخ_ووقت_ونسبليت_ثوانٍ": "pure_protobuf.helpers.datetime.unsplit_seconds",
    "بور_بروتوبوف_هيلبيرس_يتيرتولس_اقرأ_رد_نداء": "pure_protobuf.helpers.itertools.ReadCallback",
    "بور_بروتوبوف_هيلبيرس_يو_اقرأ_بيت_تشيكيد": "pure_protobuf.helpers.io.read_byte_checked",
    "بور_بروتوبوف_هيلبيرس_يو_اقرأ_تشيكيد": "pure_protobuf.helpers.io.read_checked",
    "بور_بروتوبوف_واحد_من_واحد_من": "pure_protobuf.one_of.OneOf",
    "بور_بروتوبوف_واحد_من_واحد_من_وهيتش_واحد_من_جيتير": "pure_protobuf.one_of.OneOf.which_one_of_getter",
    "بور_بروتوبوف_ويل_كنون_أي": "pure_protobuf.well_known.Any_",
    "بور_بروتوبوف_ويل_كنون_أي_فروم_ميساج": "pure_protobuf.well_known.Any_.from_message",
    "بور_بروتوبوف_ويل_كنون_أي_ينتو_ميساج": "pure_protobuf.well_known.Any_.into_message",
    "بور_بروتوبوف_ويل_كنون_تيميستامب": "pure_protobuf.well_known.Timestamp",
    "بور_بروتوبوف_ويل_كنون_تيميستامب_فروم_تاريخ_ووقت": "pure_protobuf.well_known.Timestamp.from_datetime",
    "بور_بروتوبوف_ويل_كنون_تيميستامب_ينتو_تاريخ_ووقت": "pure_protobuf.well_known.Timestamp.into_datetime",
    "بور_بروتوبوف_ويل_كنون_دوراتيون": "pure_protobuf.well_known.Duration",
    "بور_بروتوبوف_ويل_كنون_دوراتيون_فروم_فرق_زمني": "pure_protobuf.well_known.Duration.from_timedelta",
    "بور_بروتوبوف_ويل_كنون_دوراتيون_ينتو_فرق_زمني": "pure_protobuf.well_known.Duration.into_timedelta",
    "بور_بروتوبوف_يكسيبتيونس_بروتوبوف_قيمة_خطأ": "pure_protobuf.exceptions.ProtobufValueError",
    "بور_بروتوبوف_يكسيبتيونس_بروتوبوف_نوع_خطأ": "pure_protobuf.exceptions.ProtobufTypeError",
    "بور_بروتوبوف_يكسيبتيونس_ونسوبورتيد_انوتاتيون_خطأ": "pure_protobuf.exceptions.UnsupportedAnnotationError",
    "بور_بروتوبوف_يكسيبتيونس_ونيكسبيكتيد_وير_نوع_خطأ": "pure_protobuf.exceptions.UnexpectedWireTypeError",
    "بور_بروتوبوف_يكسيبتيونس_ينكوريكت_انوتاتيون_خطأ": "pure_protobuf.exceptions.IncorrectAnnotationError",
    "بور_بروتوبوف_يكسيبتيونس_ينكوريكت_قيمة_خطأ": "pure_protobuf.exceptions.IncorrectValueError",
    "بور_بروتوبوف_يكسيبتيونس_ينكوريكت_وير_نوع_خطأ": "pure_protobuf.exceptions.IncorrectWireTypeError",
    "بور_بروتوبوف_ينتيرفاسيس_اقرأ_اقرأ": "pure_protobuf.interfaces.read.Read",
    "بور_بروتوبوف_ينتيرفاسيس_اقرأ_اقرأ_تيبيد": "pure_protobuf.interfaces.read.ReadTyped",
    "بور_بروتوبوف_ينتيرفاسيس_اقرأ_اقرأ_سينجولار": "pure_protobuf.interfaces.read.ReadSingular",
    "بور_بروتوبوف_ينتيرفاسيس_اكتب_اكتب": "pure_protobuf.interfaces.write.Write",
    "بور_بروتوبوف_ينتيرفاسيس_راكم_راكم": "pure_protobuf.interfaces.accumulate.Accumulate",
    "بور_بروتوبوف_ينتيرفاسيس_ميرج_ميرج": "pure_protobuf.interfaces.merge.Merge",
    "بور_بروتوبوف_يو_بايتات_اقرأ_بايتات": "pure_protobuf.io.bytes_.ReadBytes",
    "بور_بروتوبوف_يو_بايتات_اقرأ_نص": "pure_protobuf.io.bytes_.ReadString",
    "بور_بروتوبوف_يو_بايتات_اكتب_بايتات": "pure_protobuf.io.bytes_.WriteBytes",
    "بور_بروتوبوف_يو_بايتات_اكتب_نص": "pure_protobuf.io.bytes_.WriteString",
    "بور_بروتوبوف_يو_بايتات_سكيب_بايتات": "pure_protobuf.io.bytes_.SkipBytes",
    "بور_بروتوبوف_يو_تاج_تاج": "pure_protobuf.io.tag.Tag",
    "بور_بروتوبوف_يو_تاج_تاج_اقرأ_فروم": "pure_protobuf.io.tag.Tag.read_from",
    "بور_بروتوبوف_يو_تاج_تاج_اكتب_إلى": "pure_protobuf.io.tag.Tag.write_to",
    "بور_بروتوبوف_يو_تاج_تاج_ينكود": "pure_protobuf.io.tag.Tag.encode",
    "بور_بروتوبوف_يو_ثابت_32_سكيب_ثابت_32": "pure_protobuf.io.fixed32.SkipFixed32",
    "بور_بروتوبوف_يو_ثابت_64_سكيب_ثابت_64": "pure_protobuf.io.fixed64.SkipFixed64",
    "بور_بروتوبوف_يو_ستروكت_اقرأ_ستروكت": "pure_protobuf.io.struct_.ReadStruct",
    "بور_بروتوبوف_يو_ستروكت_اكتب_ستروكت": "pure_protobuf.io.struct_.WriteStruct",
    "بور_بروتوبوف_يو_فارينت_اقرأ_توس_كومبليمينت_فارينت": "pure_protobuf.io.varint.ReadTwosComplimentVarint",
    "بور_بروتوبوف_يو_فارينت_اقرأ_زيج_زاج_فارينت": "pure_protobuf.io.varint.ReadZigZagVarint",
    "بور_بروتوبوف_يو_فارينت_اقرأ_منطقي": "pure_protobuf.io.varint.ReadBool",
    "بور_بروتوبوف_يو_فارينت_اقرأ_ونسيجنيد_فارينت": "pure_protobuf.io.varint.ReadUnsignedVarint",
    "بور_بروتوبوف_يو_فارينت_اقرأ_ينوم": "pure_protobuf.io.varint.ReadEnum",
    "بور_بروتوبوف_يو_فارينت_اكتب_توس_كومبليمينت_فارينت": "pure_protobuf.io.varint.WriteTwosComplimentVarint",
    "بور_بروتوبوف_يو_فارينت_اكتب_زيج_زاج_فارينت": "pure_protobuf.io.varint.WriteZigZagVarint",
    "بور_بروتوبوف_يو_فارينت_اكتب_منطقي": "pure_protobuf.io.varint.WriteBool",
    "بور_بروتوبوف_يو_فارينت_اكتب_ونسيجنيد_فارينت": "pure_protobuf.io.varint.WriteUnsignedVarint",
    "بور_بروتوبوف_يو_فارينت_اكتب_ينوم": "pure_protobuf.io.varint.WriteEnum",
    "بور_بروتوبوف_يو_فارينت_سكيب_فارينت": "pure_protobuf.io.varint.SkipVarint",
    "بور_بروتوبوف_يو_ورابيرس_إلى_بايتات": "pure_protobuf.io.wrappers.to_bytes",
    "بور_بروتوبوف_يو_ورابيرس_اقرأ_ريبيتيد": "pure_protobuf.io.wrappers.ReadRepeated",
    "بور_بروتوبوف_يو_ورابيرس_اقرأ_ستريكتلي_تيبيد": "pure_protobuf.io.wrappers.ReadStrictlyTyped",
    "بور_بروتوبوف_يو_ورابيرس_اقرأ_طول_ديليميتيد": "pure_protobuf.io.wrappers.ReadLengthDelimited",
    "بور_بروتوبوف_يو_ورابيرس_اقرأ_ميب_باكيد": "pure_protobuf.io.wrappers.ReadMaybePacked",
    "بور_بروتوبوف_يو_ورابيرس_اكتب_تاجيد": "pure_protobuf.io.wrappers.WriteTagged",
    "بور_بروتوبوف_يو_ورابيرس_اكتب_ريبيتيد": "pure_protobuf.io.wrappers.WriteRepeated",
    "بور_بروتوبوف_يو_ورابيرس_اكتب_طول_ديليميتيد": "pure_protobuf.io.wrappers.WriteLengthDelimited",
    "بور_بروتوبوف_يو_ورابيرس_اكتب_وبتيونال": "pure_protobuf.io.wrappers.WriteOptional",
    "بور_بروتوبوف_يو_ورل_اقرأ_ورل": "pure_protobuf.io.url.ReadUrl",
    "بور_بروتوبوف_يو_ورل_اكتب_ورل": "pure_protobuf.io.url.WriteUrl",
    "بور_بروتوبوف_يو_وير_نوع_وير_نوع": "pure_protobuf.io.wire_type.WireType",
}

PURE_PROTOBUF_CONSTS = {
    "بور_بروتوبوف_انوتاتيونس_TYPE_تشيكينج": "pure_protobuf.annotations.TYPE_CHECKING",
    "بور_بروتوبوف_ديسكريبتورس_ريكورد_TYPE_تشيكينج": "pure_protobuf.descriptors.record.TYPE_CHECKING",
    "بور_بروتوبوف_يو_بايتات_SEEK_CUR": "pure_protobuf.io.bytes_.SEEK_CUR",
    "بور_بروتوبوف_يو_ثابت_32_SEEK_CUR": "pure_protobuf.io.fixed32.SEEK_CUR",
    "بور_بروتوبوف_يو_ثابت_64_SEEK_CUR": "pure_protobuf.io.fixed64.SEEK_CUR",
    "بور_بروتوبوف_يو_وير_نوع_وير_نوع_I32": "pure_protobuf.io.wire_type.WireType.I32",
    "بور_بروتوبوف_يو_وير_نوع_وير_نوع_I64": "pure_protobuf.io.wire_type.WireType.I64",
    "بور_بروتوبوف_يو_وير_نوع_وير_نوع_LEN": "pure_protobuf.io.wire_type.WireType.LEN",
    "بور_بروتوبوف_يو_وير_نوع_وير_نوع_سجراوب": "pure_protobuf.io.wire_type.WireType.SGROUP",
    "بور_بروتوبوف_يو_وير_نوع_وير_نوع_فارينت": "pure_protobuf.io.wire_type.WireType.VARINT",
    "بور_بروتوبوف_يو_وير_نوع_وير_نوع_يجراوب": "pure_protobuf.io.wire_type.WireType.EGROUP",
}

IMPORT_MODULES = ['pure_protobuf', 'pure_protobuf.annotations', 'pure_protobuf.descriptors.record', 'pure_protobuf.exceptions', 'pure_protobuf.helpers.datetime', 'pure_protobuf.helpers.io', 'pure_protobuf.helpers.itertools', 'pure_protobuf.interfaces.accumulate', 'pure_protobuf.interfaces.merge', 'pure_protobuf.interfaces.read', 'pure_protobuf.interfaces.write', 'pure_protobuf.io.bytes_', 'pure_protobuf.io.fixed32', 'pure_protobuf.io.fixed64', 'pure_protobuf.io.struct_', 'pure_protobuf.io.tag', 'pure_protobuf.io.url', 'pure_protobuf.io.varint', 'pure_protobuf.io.wire_type', 'pure_protobuf.io.wrappers', 'pure_protobuf.message', 'pure_protobuf.one_of', 'pure_protobuf.well_known']
IMPORT_CHECK = r"(?<![\w.])(?:pure_protobuf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PURE_PROTOBUF_HELP = [
    "# pure_protobuf - مكتبة pure_protobuf للغة APL",
]

_PURE_PROTOBUF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pure_protobuf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PURE_PROTOBUF_CONSTS:
        return PURE_PROTOBUF_CONSTS[word]
    if word in PURE_PROTOBUF_FUNCS:
        return PURE_PROTOBUF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PURE_PROTOBUF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PURE_PROTOBUF_TOKEN.sub(_pure_protobuf_replace, text)

"""مولّد تلقائياً — مكتبة vonage_messages لـ APL.

مكتبة vonage_messages للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vonage_messages، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VONAGE_MESSAGES_FUNCS = {
    "فوناج_ميساجيس_ريسبونسيس_سيند_ميساج_ريسبونس": "vonage_messages.responses.SendMessageResponse",
    "فوناج_ميساجيس_موديلس_أساس_ميساج_أساس_ميساج": "vonage_messages.models.base_message.BaseMessage",
    "فوناج_ميساجيس_موديلس_ركس_أساس_ركس": "vonage_messages.models.rcs.BaseRcs",
    "فوناج_ميساجيس_موديلس_ركس_ركس_خيارات": "vonage_messages.models.rcs.RcsOptions",
    "فوناج_ميساجيس_موديلس_ركس_ركس_خيارات_كاراوسيل": "vonage_messages.models.rcs.RcsOptionsCarousel",
    "فوناج_ميساجيس_موديلس_ركس_ركس_خيارات_كارد": "vonage_messages.models.rcs.RcsOptionsCard",
    "فوناج_ميساجيس_موديلس_ركس_ركس_خيارات_كارد_هوريزونتال_ورينتاتيون_ريكويريس_يماج_اليجنمينت": "vonage_messages.models.rcs.RcsOptionsCard.horizontal_orientation_requires_image_alignment",
    "فوناج_ميساجيس_موديلس_ركس_ركس_ريساورك": "vonage_messages.models.rcs.RcsResource",
    "فوناج_ميساجيس_موديلس_ركس_ركس_سوجيستيون_أساس": "vonage_messages.models.rcs.RcsSuggestionBase",
    "فوناج_ميساجيس_موديلس_ركس_ركس_سوجيستيون_اكتيون_إنشاء_كاليندار_يفينت": "vonage_messages.models.rcs.RcsSuggestionActionCreateCalendarEvent",
    "فوناج_ميساجيس_موديلس_ركس_ركس_سوجيستيون_اكتيون_افتح_ورل": "vonage_messages.models.rcs.RcsSuggestionActionOpenUrl",
    "فوناج_ميساجيس_موديلس_ركس_ركس_سوجيستيون_اكتيون_افتح_ورل_ويبفيو": "vonage_messages.models.rcs.RcsSuggestionActionOpenUrlWebview",
    "فوناج_ميساجيس_موديلس_ركس_ركس_سوجيستيون_اكتيون_ديال": "vonage_messages.models.rcs.RcsSuggestionActionDial",
    "فوناج_ميساجيس_موديلس_ركس_ركس_سوجيستيون_اكتيون_شار_لوكاتيون": "vonage_messages.models.rcs.RcsSuggestionActionShareLocation",
    "فوناج_ميساجيس_موديلس_ركس_ركس_سوجيستيون_اكتيون_عرض_لوكاتيون": "vonage_messages.models.rcs.RcsSuggestionActionViewLocation",
    "فوناج_ميساجيس_موديلس_ركس_ركس_سوجيستيون_ريبلي": "vonage_messages.models.rcs.RcsSuggestionReply",
    "فوناج_ميساجيس_موديلس_ركس_ركس_فيديو": "vonage_messages.models.rcs.RcsVideo",
    "فوناج_ميساجيس_موديلس_ركس_ركس_كاراوسيل": "vonage_messages.models.rcs.RcsCarousel",
    "فوناج_ميساجيس_موديلس_ركس_ركس_كاراوسيل_ميساج": "vonage_messages.models.rcs.RcsCarouselMessage",
    "فوناج_ميساجيس_موديلس_ركس_ركس_كارد": "vonage_messages.models.rcs.RcsCard",
    "فوناج_ميساجيس_موديلس_ركس_ركس_كارد_ميساج": "vonage_messages.models.rcs.RcsCardMessage",
    "فوناج_ميساجيس_موديلس_ركس_ركس_كارد_ميساج_فيرتيكال_ورينتاتيون_ريكويريس_ميديا_هيغت": "vonage_messages.models.rcs.RcsCardMessage.vertical_orientation_requires_media_height",
    "فوناج_ميساجيس_موديلس_ركس_ركس_كوستوم": "vonage_messages.models.rcs.RcsCustom",
    "فوناج_ميساجيس_موديلس_ركس_ركس_ملف": "vonage_messages.models.rcs.RcsFile",
    "فوناج_ميساجيس_موديلس_ركس_ركس_نص": "vonage_messages.models.rcs.RcsText",
    "فوناج_ميساجيس_موديلس_ركس_ركس_يماج": "vonage_messages.models.rcs.RcsImage",
    "فوناج_ميساجيس_موديلس_سمس_سمس": "vonage_messages.models.sms.Sms",
    "فوناج_ميساجيس_موديلس_سمس_سمس_خيارات": "vonage_messages.models.sms.SmsOptions",
    "فوناج_ميساجيس_موديلس_فيبير_أساس_فيبير": "vonage_messages.models.viber.BaseViber",
    "فوناج_ميساجيس_موديلس_فيبير_فيبير_اكتيون": "vonage_messages.models.viber.ViberAction",
    "فوناج_ميساجيس_موديلس_فيبير_فيبير_خيارات": "vonage_messages.models.viber.ViberOptions",
    "فوناج_ميساجيس_موديلس_فيبير_فيبير_فيديو": "vonage_messages.models.viber.ViberVideo",
    "فوناج_ميساجيس_موديلس_فيبير_فيبير_فيديو_خيارات": "vonage_messages.models.viber.ViberVideoOptions",
    "فوناج_ميساجيس_موديلس_فيبير_فيبير_فيديو_خيارات_فاليدات_دوراتيون": "vonage_messages.models.viber.ViberVideoOptions.validate_duration",
    "فوناج_ميساجيس_موديلس_فيبير_فيبير_فيديو_خيارات_فاليدات_ملف_حجم": "vonage_messages.models.viber.ViberVideoOptions.validate_file_size",
    "فوناج_ميساجيس_موديلس_فيبير_فيبير_فيديو_ريساورك": "vonage_messages.models.viber.ViberVideoResource",
    "فوناج_ميساجيس_موديلس_فيبير_فيبير_ملف": "vonage_messages.models.viber.ViberFile",
    "فوناج_ميساجيس_موديلس_فيبير_فيبير_ملف_خيارات": "vonage_messages.models.viber.ViberFileOptions",
    "فوناج_ميساجيس_موديلس_فيبير_فيبير_ملف_ريساورك": "vonage_messages.models.viber.ViberFileResource",
    "فوناج_ميساجيس_موديلس_فيبير_فيبير_نص": "vonage_messages.models.viber.ViberText",
    "فوناج_ميساجيس_موديلس_فيبير_فيبير_نص_خيارات": "vonage_messages.models.viber.ViberTextOptions",
    "فوناج_ميساجيس_موديلس_فيبير_فيبير_يماج": "vonage_messages.models.viber.ViberImage",
    "فوناج_ميساجيس_موديلس_فيبير_فيبير_يماج_خيارات": "vonage_messages.models.viber.ViberImageOptions",
    "فوناج_ميساجيس_موديلس_فيبير_فيبير_يماج_ريساورك": "vonage_messages.models.viber.ViberImageResource",
    "فوناج_ميساجيس_موديلس_مس_أساس_مس": "vonage_messages.models.mms.BaseMms",
    "فوناج_ميساجيس_موديلس_مس_مس_اوديو": "vonage_messages.models.mms.MmsAudio",
    "فوناج_ميساجيس_موديلس_مس_مس_ريساورك": "vonage_messages.models.mms.MmsResource",
    "فوناج_ميساجيس_موديلس_مس_مس_فكارد": "vonage_messages.models.mms.MmsVcard",
    "فوناج_ميساجيس_موديلس_مس_مس_فيديو": "vonage_messages.models.mms.MmsVideo",
    "فوناج_ميساجيس_موديلس_مس_مس_كونتينت": "vonage_messages.models.mms.MmsContent",
    "فوناج_ميساجيس_موديلس_مس_مس_كونتينت_عنصر_اوديو": "vonage_messages.models.mms.MmsContentItemAudio",
    "فوناج_ميساجيس_موديلس_مس_مس_كونتينت_عنصر_فكارد": "vonage_messages.models.mms.MmsContentItemVcard",
    "فوناج_ميساجيس_موديلس_مس_مس_كونتينت_عنصر_فيديو": "vonage_messages.models.mms.MmsContentItemVideo",
    "فوناج_ميساجيس_موديلس_مس_مس_كونتينت_عنصر_ملف": "vonage_messages.models.mms.MmsContentItemFile",
    "فوناج_ميساجيس_موديلس_مس_مس_كونتينت_عنصر_يماج": "vonage_messages.models.mms.MmsContentItemImage",
    "فوناج_ميساجيس_موديلس_مس_مس_ملف": "vonage_messages.models.mms.MmsFile",
    "فوناج_ميساجيس_موديلس_مس_مس_نص": "vonage_messages.models.mms.MmsText",
    "فوناج_ميساجيس_موديلس_مس_مس_يماج": "vonage_messages.models.mms.MmsImage",
    "فوناج_ميساجيس_موديلس_ميسينجير_أساس_ميسينجير": "vonage_messages.models.messenger.BaseMessenger",
    "فوناج_ميساجيس_موديلس_ميسينجير_ميسينجير_اوديو": "vonage_messages.models.messenger.MessengerAudio",
    "فوناج_ميساجيس_موديلس_ميسينجير_ميسينجير_خيارات": "vonage_messages.models.messenger.MessengerOptions",
    "فوناج_ميساجيس_موديلس_ميسينجير_ميسينجير_خيارات_تشيك_تاج_يف_كاتيجوري_ميساج_تاج": "vonage_messages.models.messenger.MessengerOptions.check_tag_if_category_message_tag",
    "فوناج_ميساجيس_موديلس_ميسينجير_ميسينجير_ريساورك": "vonage_messages.models.messenger.MessengerResource",
    "فوناج_ميساجيس_موديلس_ميسينجير_ميسينجير_فيديو": "vonage_messages.models.messenger.MessengerVideo",
    "فوناج_ميساجيس_موديلس_ميسينجير_ميسينجير_ملف": "vonage_messages.models.messenger.MessengerFile",
    "فوناج_ميساجيس_موديلس_ميسينجير_ميسينجير_نص": "vonage_messages.models.messenger.MessengerText",
    "فوناج_ميساجيس_موديلس_ميسينجير_ميسينجير_يماج": "vonage_messages.models.messenger.MessengerImage",
    "فوناج_ميساجيس_موديلس_وهاتساب_أساس_وهاتساب": "vonage_messages.models.whatsapp.BaseWhatsapp",
    "فوناج_ميساجيس_موديلس_وهاتساب_ريبلينج_ينديكاتور_نص": "vonage_messages.models.whatsapp.ReplyingIndicatorText",
    "فوناج_ميساجيس_موديلس_وهاتساب_وهاتساب_اوديو": "vonage_messages.models.whatsapp.WhatsappAudio",
    "فوناج_ميساجيس_موديلس_وهاتساب_وهاتساب_اوديو_ريساورك": "vonage_messages.models.whatsapp.WhatsappAudioResource",
    "فوناج_ميساجيس_موديلس_وهاتساب_وهاتساب_تيمبلات": "vonage_messages.models.whatsapp.WhatsappTemplate",
    "فوناج_ميساجيس_موديلس_وهاتساب_وهاتساب_تيمبلات_ريساورك": "vonage_messages.models.whatsapp.WhatsappTemplateResource",
    "فوناج_ميساجيس_موديلس_وهاتساب_وهاتساب_تيمبلات_سيتينجس": "vonage_messages.models.whatsapp.WhatsappTemplateSettings",
    "فوناج_ميساجيس_موديلس_وهاتساب_وهاتساب_ستيكير": "vonage_messages.models.whatsapp.WhatsappSticker",
    "فوناج_ميساجيس_موديلس_وهاتساب_وهاتساب_ستيكير_ورل": "vonage_messages.models.whatsapp.WhatsappStickerUrl",
    "فوناج_ميساجيس_موديلس_وهاتساب_وهاتساب_ستيكير_يد": "vonage_messages.models.whatsapp.WhatsappStickerId",
    "فوناج_ميساجيس_موديلس_وهاتساب_وهاتساب_فيديو": "vonage_messages.models.whatsapp.WhatsappVideo",
    "فوناج_ميساجيس_موديلس_وهاتساب_وهاتساب_فيديو_ريساورك": "vonage_messages.models.whatsapp.WhatsappVideoResource",
    "فوناج_ميساجيس_موديلس_وهاتساب_وهاتساب_كوستوم": "vonage_messages.models.whatsapp.WhatsappCustom",
    "فوناج_ميساجيس_موديلس_وهاتساب_وهاتساب_كونتيكست": "vonage_messages.models.whatsapp.WhatsappContext",
    "فوناج_ميساجيس_موديلس_وهاتساب_وهاتساب_ملف": "vonage_messages.models.whatsapp.WhatsappFile",
    "فوناج_ميساجيس_موديلس_وهاتساب_وهاتساب_ملف_ريساورك": "vonage_messages.models.whatsapp.WhatsappFileResource",
    "فوناج_ميساجيس_موديلس_وهاتساب_وهاتساب_نص": "vonage_messages.models.whatsapp.WhatsappText",
    "فوناج_ميساجيس_موديلس_وهاتساب_وهاتساب_يماج": "vonage_messages.models.whatsapp.WhatsappImage",
    "فوناج_ميساجيس_موديلس_وهاتساب_وهاتساب_يماج_ريساورك": "vonage_messages.models.whatsapp.WhatsappImageResource",
    "فوناج_ميساجيس_موديلس_يميل_أساس_يميل": "vonage_messages.models.email.BaseEmail",
    "فوناج_ميساجيس_موديلس_يميل_يميل_اديتيونال_ريسيبينت": "vonage_messages.models.email.EmailAdditionalRecipient",
    "فوناج_ميساجيس_موديلس_يميل_يميل_خيارات": "vonage_messages.models.email.EmailOptions",
    "فوناج_ميساجيس_موديلس_يميل_يميل_كونتينت": "vonage_messages.models.email.EmailContent",
    "فوناج_ميساجيس_موديلس_يميل_يميل_كونتينت_عنصر_نص": "vonage_messages.models.email.EmailContentItemText",
    "فوناج_ميساجيس_موديلس_يميل_يميل_كونتينت_عنصر_هتمل": "vonage_messages.models.email.EmailContentItemHtml",
    "فوناج_ميساجيس_موديلس_يميل_يميل_نص": "vonage_messages.models.email.EmailText",
    "فوناج_ميساجيس_موديلس_يميل_يميل_هتمل": "vonage_messages.models.email.EmailHtml",
    "فوناج_ميساجيس_موديلس_يميل_يميل_هتمل_كونتينت": "vonage_messages.models.email.EmailHtmlContent",
    "فوناج_ميساجيس_موديلس_ينومس_تشانيل_نوع": "vonage_messages.models.enums.ChannelType",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_كاتيجوري": "vonage_messages.models.enums.RcsCategory",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_كارد_ورينتاتيون": "vonage_messages.models.enums.RcsCardOrientation",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_كارد_ويدث": "vonage_messages.models.enums.RcsCardWidth",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_ميديا_هيغت": "vonage_messages.models.enums.RcsMediaHeight",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_يماج_اليجنمينت": "vonage_messages.models.enums.RcsImageAlignment",
    "فوناج_ميساجيس_موديلس_ينومس_ريبلينج_ينديكاتور_نوع": "vonage_messages.models.enums.ReplyingIndicatorType",
    "فوناج_ميساجيس_موديلس_ينومس_سوجيستيون_نوع": "vonage_messages.models.enums.SuggestionType",
    "فوناج_ميساجيس_موديلس_ينومس_مس_كونتينت_عنصر_نوع": "vonage_messages.models.enums.MmsContentItemType",
    "فوناج_ميساجيس_موديلس_ينومس_ميساج_نوع": "vonage_messages.models.enums.MessageType",
    "فوناج_ميساجيس_موديلس_ينومس_ورل_ويبفيو_عرض_نمط": "vonage_messages.models.enums.UrlWebviewViewMode",
    "فوناج_ميساجيس_موديلس_ينومس_ويبهوك_فيرسيون": "vonage_messages.models.enums.WebhookVersion",
    "فوناج_ميساجيس_موديلس_ينومس_يميل_بريوريتي": "vonage_messages.models.enums.EmailPriority",
    "فوناج_ميساجيس_موديلس_ينومس_يميل_سينسيتيفيتي": "vonage_messages.models.enums.EmailSensitivity",
    "فوناج_ميساجيس_موديلس_ينومس_يميل_كونتينت_عنصر_نوع": "vonage_messages.models.enums.EmailContentItemType",
    "فوناج_ميساجيس_موديلس_ينومس_يميل_يمبورتانك": "vonage_messages.models.enums.EmailImportance",
    "فوناج_ميساجيس_موديلس_ينومس_ينكودينج_نوع": "vonage_messages.models.enums.EncodingType",
    "فوناج_ميساجيس_ميساجيس_ميساجيس": "vonage_messages.messages.Messages",
    "فوناج_ميساجيس_ميساجيس_ميساجيس_ريفوك_ركس_ميساج": "vonage_messages.messages.Messages.revoke_rcs_message",
    "فوناج_ميساجيس_ميساجيس_ميساجيس_سيند": "vonage_messages.messages.Messages.send",
    "فوناج_ميساجيس_ميساجيس_ميساجيس_مارك_وهاتساب_ميساج_اقرأ": "vonage_messages.messages.Messages.mark_whatsapp_message_read",
}

VONAGE_MESSAGES_CONSTS = {
    "فوناج_ميساجيس_موديلس_ينومس_تشانيل_نوع_EMAIL": "vonage_messages.models.enums.ChannelType.EMAIL",
    "فوناج_ميساجيس_موديلس_ينومس_تشانيل_نوع_MMS": "vonage_messages.models.enums.ChannelType.MMS",
    "فوناج_ميساجيس_موديلس_ينومس_تشانيل_نوع_RCS": "vonage_messages.models.enums.ChannelType.RCS",
    "فوناج_ميساجيس_موديلس_ينومس_تشانيل_نوع_SMS": "vonage_messages.models.enums.ChannelType.SMS",
    "فوناج_ميساجيس_موديلس_ينومس_تشانيل_نوع_VIBER": "vonage_messages.models.enums.ChannelType.VIBER",
    "فوناج_ميساجيس_موديلس_ينومس_تشانيل_نوع_ميسينجير": "vonage_messages.models.enums.ChannelType.MESSENGER",
    "فوناج_ميساجيس_موديلس_ينومس_تشانيل_نوع_وهاتساب": "vonage_messages.models.enums.ChannelType.WHATSAPP",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_كاتيجوري_اكنوليدجيمينت": "vonage_messages.models.enums.RcsCategory.ACKNOWLEDGEMENT",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_كاتيجوري_اوثينتيكاتيون": "vonage_messages.models.enums.RcsCategory.AUTHENTICATION",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_كاتيجوري_بروموتيون": "vonage_messages.models.enums.RcsCategory.PROMOTION",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_كاتيجوري_ترانساكتيون": "vonage_messages.models.enums.RcsCategory.TRANSACTION",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_كاتيجوري_سيرفيك_ريكويست": "vonage_messages.models.enums.RcsCategory.SERVICE_REQUEST",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_كارد_ورينتاتيون_فيرتيكال": "vonage_messages.models.enums.RcsCardOrientation.VERTICAL",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_كارد_ورينتاتيون_هوريزونتال": "vonage_messages.models.enums.RcsCardOrientation.HORIZONTAL",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_كارد_ويدث_SMALL": "vonage_messages.models.enums.RcsCardWidth.SMALL",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_كارد_ويدث_ميديوم": "vonage_messages.models.enums.RcsCardWidth.MEDIUM",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_ميديا_هيغت_SHORT": "vonage_messages.models.enums.RcsMediaHeight.SHORT",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_ميديا_هيغت_TALL": "vonage_messages.models.enums.RcsMediaHeight.TALL",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_ميديا_هيغت_ميديوم": "vonage_messages.models.enums.RcsMediaHeight.MEDIUM",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_يماج_اليجنمينت_LEFT": "vonage_messages.models.enums.RcsImageAlignment.LEFT",
    "فوناج_ميساجيس_موديلس_ينومس_ركس_يماج_اليجنمينت_RIGHT": "vonage_messages.models.enums.RcsImageAlignment.RIGHT",
    "فوناج_ميساجيس_موديلس_ينومس_ريبلينج_ينديكاتور_نوع_TEXT": "vonage_messages.models.enums.ReplyingIndicatorType.TEXT",
    "فوناج_ميساجيس_موديلس_ينومس_سوجيستيون_نوع_DIAL": "vonage_messages.models.enums.SuggestionType.DIAL",
    "فوناج_ميساجيس_موديلس_ينومس_سوجيستيون_نوع_OPEN_URL": "vonage_messages.models.enums.SuggestionType.OPEN_URL",
    "فوناج_ميساجيس_موديلس_ينومس_سوجيستيون_نوع_OPEN_URL_IN_ويبفيو": "vonage_messages.models.enums.SuggestionType.OPEN_URL_IN_WEBVIEW",
    "فوناج_ميساجيس_موديلس_ينومس_سوجيستيون_نوع_REPLY": "vonage_messages.models.enums.SuggestionType.REPLY",
    "فوناج_ميساجيس_موديلس_ينومس_سوجيستيون_نوع_SHARE_لوكاتيون": "vonage_messages.models.enums.SuggestionType.SHARE_LOCATION",
    "فوناج_ميساجيس_موديلس_ينومس_سوجيستيون_نوع_VIEW_لوكاتيون": "vonage_messages.models.enums.SuggestionType.VIEW_LOCATION",
    "فوناج_ميساجيس_موديلس_ينومس_سوجيستيون_نوع_إنشاء_كاليندار_EVENT": "vonage_messages.models.enums.SuggestionType.CREATE_CALENDAR_EVENT",
    "فوناج_ميساجيس_موديلس_ينومس_مس_كونتينت_عنصر_نوع_AUDIO": "vonage_messages.models.enums.MmsContentItemType.AUDIO",
    "فوناج_ميساجيس_موديلس_ينومس_مس_كونتينت_عنصر_نوع_FILE": "vonage_messages.models.enums.MmsContentItemType.FILE",
    "فوناج_ميساجيس_موديلس_ينومس_مس_كونتينت_عنصر_نوع_IMAGE": "vonage_messages.models.enums.MmsContentItemType.IMAGE",
    "فوناج_ميساجيس_موديلس_ينومس_مس_كونتينت_عنصر_نوع_VCARD": "vonage_messages.models.enums.MmsContentItemType.VCARD",
    "فوناج_ميساجيس_موديلس_ينومس_مس_كونتينت_عنصر_نوع_VIDEO": "vonage_messages.models.enums.MmsContentItemType.VIDEO",
    "فوناج_ميساجيس_موديلس_ينومس_ميساج_نوع_AUDIO": "vonage_messages.models.enums.MessageType.AUDIO",
    "فوناج_ميساجيس_موديلس_ينومس_ميساج_نوع_CARD": "vonage_messages.models.enums.MessageType.CARD",
    "فوناج_ميساجيس_موديلس_ينومس_ميساج_نوع_FILE": "vonage_messages.models.enums.MessageType.FILE",
    "فوناج_ميساجيس_موديلس_ينومس_ميساج_نوع_HTML": "vonage_messages.models.enums.MessageType.HTML",
    "فوناج_ميساجيس_موديلس_ينومس_ميساج_نوع_IMAGE": "vonage_messages.models.enums.MessageType.IMAGE",
    "فوناج_ميساجيس_موديلس_ينومس_ميساج_نوع_TEXT": "vonage_messages.models.enums.MessageType.TEXT",
    "فوناج_ميساجيس_موديلس_ينومس_ميساج_نوع_VCARD": "vonage_messages.models.enums.MessageType.VCARD",
    "فوناج_ميساجيس_موديلس_ينومس_ميساج_نوع_VIDEO": "vonage_messages.models.enums.MessageType.VIDEO",
    "فوناج_ميساجيس_موديلس_ينومس_ميساج_نوع_تيمبلات": "vonage_messages.models.enums.MessageType.TEMPLATE",
    "فوناج_ميساجيس_موديلس_ينومس_ميساج_نوع_ستيكير": "vonage_messages.models.enums.MessageType.STICKER",
    "فوناج_ميساجيس_موديلس_ينومس_ميساج_نوع_كاراوسيل": "vonage_messages.models.enums.MessageType.CAROUSEL",
    "فوناج_ميساجيس_موديلس_ينومس_ميساج_نوع_كوستوم": "vonage_messages.models.enums.MessageType.CUSTOM",
    "فوناج_ميساجيس_موديلس_ينومس_ميساج_نوع_كونتينت": "vonage_messages.models.enums.MessageType.CONTENT",
    "فوناج_ميساجيس_موديلس_ينومس_ورل_ويبفيو_عرض_نمط_FULL": "vonage_messages.models.enums.UrlWebviewViewMode.FULL",
    "فوناج_ميساجيس_موديلس_ينومس_ورل_ويبفيو_عرض_نمط_HALF": "vonage_messages.models.enums.UrlWebviewViewMode.HALF",
    "فوناج_ميساجيس_موديلس_ينومس_ورل_ويبفيو_عرض_نمط_TALL": "vonage_messages.models.enums.UrlWebviewViewMode.TALL",
    "فوناج_ميساجيس_موديلس_ينومس_ويبهوك_فيرسيون_V0_1": "vonage_messages.models.enums.WebhookVersion.V0_1",
    "فوناج_ميساجيس_موديلس_ينومس_ويبهوك_فيرسيون_V1": "vonage_messages.models.enums.WebhookVersion.V1",
    "فوناج_ميساجيس_موديلس_ينومس_يميل_بريوريتي_NON_ورجينت": "vonage_messages.models.enums.EmailPriority.NON_URGENT",
    "فوناج_ميساجيس_موديلس_ينومس_يميل_بريوريتي_نورمال": "vonage_messages.models.enums.EmailPriority.NORMAL",
    "فوناج_ميساجيس_موديلس_ينومس_يميل_بريوريتي_ورجينت": "vonage_messages.models.enums.EmailPriority.URGENT",
    "فوناج_ميساجيس_موديلس_ينومس_يميل_سينسيتيفيتي_بريفات": "vonage_messages.models.enums.EmailSensitivity.PRIVATE",
    "فوناج_ميساجيس_موديلس_ينومس_يميل_سينسيتيفيتي_بيرسونال": "vonage_messages.models.enums.EmailSensitivity.PERSONAL",
    "فوناج_ميساجيس_موديلس_ينومس_يميل_سينسيتيفيتي_كومباني_كونفيدينتيال": "vonage_messages.models.enums.EmailSensitivity.COMPANY_CONFIDENTIAL",
    "فوناج_ميساجيس_موديلس_ينومس_يميل_كونتينت_عنصر_نوع_HTML": "vonage_messages.models.enums.EmailContentItemType.HTML",
    "فوناج_ميساجيس_موديلس_ينومس_يميل_كونتينت_عنصر_نوع_TEXT": "vonage_messages.models.enums.EmailContentItemType.TEXT",
    "فوناج_ميساجيس_موديلس_ينومس_يميل_يمبورتانك_HIGH": "vonage_messages.models.enums.EmailImportance.HIGH",
    "فوناج_ميساجيس_موديلس_ينومس_يميل_يمبورتانك_LOW": "vonage_messages.models.enums.EmailImportance.LOW",
    "فوناج_ميساجيس_موديلس_ينومس_يميل_يمبورتانك_نورمال": "vonage_messages.models.enums.EmailImportance.NORMAL",
    "فوناج_ميساجيس_موديلس_ينومس_ينكودينج_نوع_AUTO": "vonage_messages.models.enums.EncodingType.AUTO",
    "فوناج_ميساجيس_موديلس_ينومس_ينكودينج_نوع_TEXT": "vonage_messages.models.enums.EncodingType.TEXT",
    "فوناج_ميساجيس_موديلس_ينومس_ينكودينج_نوع_ونيكود": "vonage_messages.models.enums.EncodingType.UNICODE",
}

IMPORT_MODULES = ['vonage_messages', 'vonage_messages.messages', 'vonage_messages.models.base_message', 'vonage_messages.models.email', 'vonage_messages.models.enums', 'vonage_messages.models.messenger', 'vonage_messages.models.mms', 'vonage_messages.models.rcs', 'vonage_messages.models.sms', 'vonage_messages.models.viber', 'vonage_messages.models.whatsapp', 'vonage_messages.responses']
IMPORT_CHECK = r"(?<![\w.])(?:vonage_messages)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VONAGE_MESSAGES_HELP = [
    "# vonage_messages - مكتبة vonage_messages للغة APL",
]

_VONAGE_MESSAGES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vonage_messages_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VONAGE_MESSAGES_CONSTS:
        return VONAGE_MESSAGES_CONSTS[word]
    if word in VONAGE_MESSAGES_FUNCS:
        return VONAGE_MESSAGES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VONAGE_MESSAGES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VONAGE_MESSAGES_TOKEN.sub(_vonage_messages_replace, text)

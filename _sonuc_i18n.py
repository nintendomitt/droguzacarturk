# -*- coding: utf-8 -*-
"""
Oncesi-sonrasi (sonuc) blogunun yabanci dil metinleri.

Gorseller ve tarihler TR sayfadaki "sonuc" verisinden gelir; burada yalnizca
metinler cevrilir. Zorunlu uyari ve onam notu (Saglik Hizmetlerinde Tanitim ve
Bilgilendirme Faaliyetleri Hk. Yonetmelik m.7) her dilde aynen yer alir.
Bir sayfanin yabanci dildeki surumunde gorsel istenmiyorsa SAYFA kaydini silin.
"""

UI = {
 "en": {"eyebrow": "Treatment result", "cekim": "Photographed", "islem": "Procedure date",
        "warn": "Results of any surgical or interventional procedure vary from person to person. You are advised to obtain a detailed opinion from your physician before the procedure.",
        "legal": "The images belong to a real patient of Assoc. Prof. Dr. Tahsin Oğuz Acartürk and are shared for information purposes with the patient's written informed consent, obtained through the Visual Content Recording and Processing Consent Form. No retouching, filters or editing have been applied; only areas outside the treated region have been cropped."},
 "de": {"eyebrow": "Behandlungsergebnis", "cekim": "Aufnahme", "islem": "Eingriffsdatum",
        "warn": "Die Ergebnisse jedes chirurgischen oder interventionellen Eingriffs können von Person zu Person variieren. Vor dem Eingriff wird empfohlen, eine ausführliche ärztliche Beratung einzuholen.",
        "legal": "Die Bilder gehören zu einem echten Patienten von Doz. Dr. Tahsin Oğuz Acartürk und werden mit der schriftlichen Einwilligung des Patienten (Einwilligungsformular zur Aufnahme und Verarbeitung von Bildinhalten) zu Informationszwecken veröffentlicht. Es wurden keine Retusche, Filter oder Bearbeitung vorgenommen; lediglich Bereiche außerhalb der behandelten Region wurden zugeschnitten."},
 "ru": {"eyebrow": "Результат лечения", "cekim": "Снимок", "islem": "Дата операции",
        "warn": "Результаты любого хирургического или инвазивного вмешательства индивидуальны. Перед вмешательством рекомендуется получить подробную консультацию врача.",
        "legal": "Фотографии принадлежат реальному пациенту доц. д-ра Тахсина Огуза Аджартюрка и публикуются в информационных целях с письменного информированного согласия пациента (форма согласия на съёмку и обработку визуальных материалов). Ретушь, фильтры и обработка не применялись; обрезаны только области за пределами зоны лечения."},
 "ar": {"eyebrow": "نتيجة العلاج", "cekim": "تاريخ التصوير", "islem": "تاريخ العملية",
        "warn": "قد تختلف نتائج أي إجراء جراحي أو تداخلي من شخص لآخر. يُنصح بالحصول على رأي مفصل من طبيبك قبل الإجراء.",
        "legal": "الصور تعود لمريض حقيقي للدكتور طحسين أوغوز أجارتورك، وتُنشر لأغراض التوعية بموافقة المريض الخطية المستنيرة عبر نموذج الموافقة على تسجيل المحتوى المرئي ومعالجته. لم يُجرَ أي تنقيح أو فلتر أو تعديل؛ وقُصّت فقط المناطق الواقعة خارج منطقة العلاج."},
}

SAYFA = {
 "hidradenit": {
  "en": {"baslik": "Wide excision and reconstruction for axillary hidradenitis",
         "aciklama": "Before and after treatment in a patient with advanced axillary hidradenitis suppurativa, in whom the entire diseased area was removed and reconstructed.",
         "konu": "Hidradenitis suppurativa (axillary)", "islem_tarihi": "October 2015",
         "oncesi": {"etiket": "Before treatment", "tarih": "15 October 2015",
                    "alt": "Advanced hidradenitis suppurativa of the armpit: swelling, abscesses and draining tracts — before treatment"},
         "sonrasi": {"etiket": "After treatment", "tarih": "29 October 2016",
                     "alt": "Armpit after hidradenitis surgery: the diseased area removed and reconstructed, healed armpit"}},
  "de": {"baslik": "Weite Exzision und Rekonstruktion bei Hidradenitis der Achsel",
         "aciklama": "Vor und nach der Behandlung bei einem Patienten mit fortgeschrittener Hidradenitis suppurativa der Achsel, bei dem das gesamte erkrankte Areal entfernt und rekonstruiert wurde.",
         "konu": "Hidradenitis suppurativa (Achsel)", "islem_tarihi": "Oktober 2015",
         "oncesi": {"etiket": "Vor der Behandlung", "tarih": "15. Oktober 2015",
                    "alt": "Fortgeschrittene Hidradenitis suppurativa der Achsel: Schwellung, Abszesse und nässende Gänge — vor der Behandlung"},
         "sonrasi": {"etiket": "Nach der Behandlung", "tarih": "29. Oktober 2016",
                     "alt": "Achsel nach Hidradenitis-Operation: erkranktes Areal entfernt und rekonstruiert, abgeheilt"}},
  "ru": {"baslik": "Широкое иссечение и реконструкция при гидрадените подмышечной области",
         "aciklama": "До и после лечения у пациента с запущенным гнойным гидраденитом подмышечной области, у которого вся поражённая зона была удалена и восстановлена.",
         "konu": "Гнойный гидраденит (подмышечная область)", "islem_tarihi": "октябрь 2015 г.",
         "oncesi": {"etiket": "До лечения", "tarih": "15 октября 2015 г.",
                    "alt": "Запущенный гнойный гидраденит подмышечной области: отёк, абсцессы и свищевые ходы — до лечения"},
         "sonrasi": {"etiket": "После лечения", "tarih": "29 октября 2016 г.",
                     "alt": "Подмышечная область после операции по поводу гидраденита: поражённая зона удалена и восстановлена"}},
  "ar": {"baslik": "الاستئصال الواسع والترميم في التهاب الغدد العرقية القيحي في الإبط",
         "aciklama": "قبل العلاج وبعده لدى مريض مصاب بالتهاب الغدد العرقية القيحي المتقدم في الإبط، أُزيلت لديه المنطقة المصابة كاملةً ورُمّمت.",
         "konu": "التهاب الغدد العرقية القيحي (الإبط)", "islem_tarihi": "أكتوبر 2015",
         "oncesi": {"etiket": "قبل العلاج", "tarih": "15 أكتوبر 2015",
                    "alt": "التهاب الغدد العرقية القيحي المتقدم في الإبط: تورم وخراجات وأنفاق مفرزة — قبل العلاج"},
         "sonrasi": {"etiket": "بعد العلاج", "tarih": "29 أكتوبر 2016",
                     "alt": "الإبط بعد جراحة التهاب الغدد العرقية: أُزيلت المنطقة المصابة ورُمّمت والتأم الجرح"}},
 },
 "bacakta-lenfodem": {
  "en": {"baslik": "Leg lymphedema: before and after treatment",
         "aciklama": "Before and after treatment in a patient with advanced lymphedema of the leg.",
         "konu": "Lymphedema of the leg (lower limb lymphedema)",
         "oncesi": {"etiket": "Before treatment", "tarih": "23 January 2023",
                    "alt": "Advanced leg lymphedema: marked swelling and skin folds from knee to ankle — before treatment"},
         "sonrasi": {"etiket": "After treatment", "tarih": "28 October 2024",
                     "alt": "Leg lymphedema after treatment: reduced leg volume with clearer knee and calf contours"}},
  "de": {"baslik": "Lymphödem des Beins: vor und nach der Behandlung",
         "aciklama": "Vor und nach der Behandlung bei einem Patienten mit fortgeschrittenem Lymphödem des Beins.",
         "konu": "Lymphödem des Beins (Lymphödem der unteren Extremität)",
         "oncesi": {"etiket": "Vor der Behandlung", "tarih": "23. Januar 2023",
                    "alt": "Fortgeschrittenes Beinlymphödem: deutliche Schwellung und Hautfalten vom Knie bis zum Knöchel — vor der Behandlung"},
         "sonrasi": {"etiket": "Nach der Behandlung", "tarih": "28. Oktober 2024",
                     "alt": "Beinlymphödem nach der Behandlung: geringeres Beinvolumen, deutlichere Knie- und Wadenkontur"}},
  "ru": {"baslik": "Лимфедема ноги: до и после лечения",
         "aciklama": "До и после лечения у пациента с запущенной лимфедемой ноги.",
         "konu": "Лимфедема ноги (лимфедема нижней конечности)",
         "oncesi": {"etiket": "До лечения", "tarih": "23 января 2023 г.",
                    "alt": "Запущенная лимфедема ноги: выраженный отёк и кожные складки от колена до лодыжки — до лечения"},
         "sonrasi": {"etiket": "После лечения", "tarih": "28 октября 2024 г.",
                     "alt": "Лимфедема ноги после лечения: уменьшение объёма ноги, более чёткие контуры колена и голени"}},
  "ar": {"baslik": "الوذمة اللمفية في الساق: قبل العلاج وبعده",
         "aciklama": "قبل العلاج وبعده لدى مريض مصاب بوذمة لمفية متقدمة في الساق.",
         "konu": "الوذمة اللمفية في الساق (الطرف السفلي)",
         "oncesi": {"etiket": "قبل العلاج", "tarih": "23 يناير 2023",
                    "alt": "وذمة لمفية متقدمة في الساق: تورم واضح وطيات جلدية من الركبة إلى الكاحل — قبل العلاج"},
         "sonrasi": {"etiket": "بعد العلاج", "tarih": "28 أكتوبر 2024",
                     "alt": "الوذمة اللمفية في الساق بعد العلاج: انخفاض حجم الساق ووضوح حدود الركبة وربلة الساق"}},
 },
}


def yerel(so, key, lg):
    """TR sonuc verisinin ilgili dile cevrilmis kopyasi; ceviri yoksa None."""
    if lg == "tr":
        return so
    t = SAYFA.get(key, {}).get(lg)
    if not t:
        return None
    out = dict(so)
    for k in ("baslik", "aciklama", "konu"):
        if k in t:
            out[k] = t[k]
    if so.get("islem_tarihi"):
        out["islem_tarihi"] = t.get("islem_tarihi", so["islem_tarihi"])
    for k in ("oncesi", "sonrasi"):
        d = dict(so[k])
        d.update(t[k])
        out[k] = d
    return out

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
  "en": {"baslik": "Leg lymphedema: before and after surgery",
         "aciklama": "Before and after surgery in two of our patients with leg lymphedema.",
         "konu": "Lymphedema of the leg (lower limb lymphedema)",
         "vakalar": [
          {"ad": "Case 1 · Advanced leg lymphedema",
           "oncesi": {"etiket": "Before surgery", "tarih": "23 January 2023",
                      "alt": "Advanced leg lymphedema: marked swelling and skin folds from knee to ankle — before surgery"},
           "sonrasi": {"etiket": "After surgery", "tarih": "28 October 2024",
                       "alt": "Leg lymphedema after surgery: reduced leg volume with clearer knee and calf contours"}},
          {"ad": "Case 2 · One-sided leg lymphedema, 6 weeks after surgery",
           "oncesi": {"etiket": "Before surgery", "tarih": "5 October 2026",
                      "alt": "Lymphedema of the left leg: swelling from below the knee to the top of the foot with an ankle skin fold — before surgery, both legs from the front"},
           "sonrasi": {"etiket": "After surgery", "tarih": "24 November 2026",
                       "alt": "Lymphedema of the left leg, week 6 after surgery: less swelling at the ankle and top of the foot — both legs from the front"}}]},
  "de": {"baslik": "Lymphödem des Beins: vor und nach der Operation",
         "aciklama": "Vor und nach der Operation bei zwei unserer Patienten mit Beinlymphödem.",
         "konu": "Lymphödem des Beins (Lymphödem der unteren Extremität)",
         "vakalar": [
          {"ad": "Fall 1 · Fortgeschrittenes Beinlymphödem",
           "oncesi": {"etiket": "Vor der Operation", "tarih": "23. Januar 2023",
                      "alt": "Fortgeschrittenes Beinlymphödem: deutliche Schwellung und Hautfalten vom Knie bis zum Knöchel — vor der Operation"},
           "sonrasi": {"etiket": "Nach der Operation", "tarih": "28. Oktober 2024",
                       "alt": "Beinlymphödem nach der Operation: geringeres Beinvolumen, deutlichere Knie- und Wadenkontur"}},
          {"ad": "Fall 2 · Einseitiges Beinlymphödem, 6 Wochen nach der Operation",
           "oncesi": {"etiket": "Vor der Operation", "tarih": "5. Oktober 2026",
                      "alt": "Lymphödem des linken Beins: Schwellung vom Unterschenkel bis zum Fußrücken mit Hautfalte am Knöchel — vor der Operation, beide Beine von vorn"},
           "sonrasi": {"etiket": "Nach der Operation", "tarih": "24. November 2026",
                       "alt": "Lymphödem des linken Beins, 6. Woche nach der Operation: geringere Schwellung an Knöchel und Fußrücken — beide Beine von vorn"}}]},
  "ru": {"baslik": "Лимфедема ноги: до и после операции",
         "aciklama": "До и после операции у двух наших пациентов с лимфедемой ноги.",
         "konu": "Лимфедема ноги (лимфедема нижней конечности)",
         "vakalar": [
          {"ad": "Случай 1 · Запущенная лимфедема ноги",
           "oncesi": {"etiket": "До операции", "tarih": "23 января 2023 г.",
                      "alt": "Запущенная лимфедема ноги: выраженный отёк и кожные складки от колена до лодыжки — до операции"},
           "sonrasi": {"etiket": "После операции", "tarih": "28 октября 2024 г.",
                       "alt": "Лимфедема ноги после операции: уменьшение объёма ноги, более чёткие контуры колена и голени"}},
          {"ad": "Случай 2 · Односторонняя лимфедема ноги, 6 недель после операции",
           "oncesi": {"etiket": "До операции", "tarih": "5 октября 2026 г.",
                      "alt": "Лимфедема левой ноги: отёк от голени до тыла стопы, складка в области лодыжки — до операции, обе ноги спереди"},
           "sonrasi": {"etiket": "После операции", "tarih": "24 ноября 2026 г.",
                       "alt": "Лимфедема левой ноги, 6-я неделя после операции: уменьшение отёка в области лодыжки и тыла стопы — обе ноги спереди"}}]},
  "ar": {"baslik": "الوذمة اللمفية في الساق: قبل الجراحة وبعدها",
         "aciklama": "قبل الجراحة وبعدها لدى اثنين من مرضانا المصابين بالوذمة اللمفية في الساق.",
         "konu": "الوذمة اللمفية في الساق (الطرف السفلي)",
         "vakalar": [
          {"ad": "الحالة 1 · وذمة لمفية متقدمة في الساق",
           "oncesi": {"etiket": "قبل الجراحة", "tarih": "23 يناير 2023",
                      "alt": "وذمة لمفية متقدمة في الساق: تورم واضح وطيات جلدية من الركبة إلى الكاحل — قبل الجراحة"},
           "sonrasi": {"etiket": "بعد الجراحة", "tarih": "28 أكتوبر 2024",
                       "alt": "الوذمة اللمفية في الساق بعد الجراحة: انخفاض حجم الساق ووضوح حدود الركبة وربلة الساق"}},
          {"ad": "الحالة 2 · وذمة لمفية في ساق واحدة، بعد 6 أسابيع من الجراحة",
           "oncesi": {"etiket": "قبل الجراحة", "tarih": "5 أكتوبر 2026",
                      "alt": "وذمة لمفية في الساق اليسرى: تورم من أسفل الركبة حتى ظهر القدم مع طية عند الكاحل — قبل الجراحة، الساقان من الأمام"},
           "sonrasi": {"etiket": "بعد الجراحة", "tarih": "24 نوفمبر 2026",
                       "alt": "وذمة لمفية في الساق اليسرى، الأسبوع السادس بعد الجراحة: تراجع التورم عند الكاحل وظهر القدم — الساقان من الأمام"}}]},
 },}


SAYFA["lenfodem"] = SAYFA["bacakta-lenfodem"]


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
    if so.get("vakalar"):
        tv = t.get("vakalar") or []
        if len(tv) != len(so["vakalar"]):
            return None
        vs = []
        for v, tvv in zip(so["vakalar"], tv):
            nv = dict(v)
            if "ad" in tvv:
                nv["ad"] = tvv["ad"]
            for k in ("oncesi", "sonrasi"):
                d = dict(v[k]); d.update(tvv[k]); nv[k] = d
            vs.append(nv)
        out["vakalar"] = vs
        return out
    for k in ("oncesi", "sonrasi"):
        d = dict(so[k])
        d.update(t[k])
        out[k] = d
    return out

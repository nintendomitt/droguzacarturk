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
  "en": {"baslik": "Hidradenitis: before and after surgery", "aciklama": "Before and after surgery in our patients.",
         "konu": "Hidradenitis suppurativa",
         "vakalar": [
          {"ad": "Case 1 · Advanced Axillary Hidradenitis", "islem": "Wide Excision and Reconstruction",
           "oncesi": {"etiket": "Before surgery", "tarih": "15 October 2015", "alt": "Advanced hidradenitis suppurativa of the armpit: swelling, abscesses and draining tracts — before surgery"},
           "sonrasi": {"etiket": "After surgery", "tarih": "29 October 2016", "alt": "Armpit after hidradenitis surgery: the diseased area removed and reconstructed, healed armpit"}},
          {"ad": "Case 2 · Skin Cancer Arising in Sacral Hidradenitis", "islem": "Excision and Reconstruction with Regional Tissue",
           "oncesi": {"etiket": "Before surgery", "tarih": "7 January 2008", "alt": "Skin cancer arising in long-standing sacral hidradenitis, surgical margins marked — before surgery"},
           "sonrasi": {"etiket": "After surgery", "tarih": "7 July 2008", "alt": "Sacral region after excision and reconstruction with regional tissue, healed — after surgery"}}]},
  "de": {"baslik": "Hidradenitis: vor und nach der Operation", "aciklama": "Unsere Patientinnen und Patienten vor und nach der Operation.",
         "konu": "Hidradenitis suppurativa",
         "vakalar": [
          {"ad": "Fall 1 · Fortgeschrittene Hidradenitis der Achsel", "islem": "Weite Exzision und Rekonstruktion",
           "oncesi": {"etiket": "Vor der Operation", "tarih": "15. Oktober 2015", "alt": "Fortgeschrittene Hidradenitis suppurativa der Achsel: Schwellung, Abszesse und nässende Gänge — vor der Operation"},
           "sonrasi": {"etiket": "Nach der Operation", "tarih": "29. Oktober 2016", "alt": "Achsel nach Hidradenitis-Operation: erkranktes Areal entfernt und rekonstruiert, abgeheilt"}},
          {"ad": "Fall 2 · Hautkrebs auf dem Boden einer sakralen Hidradenitis", "islem": "Exzision und Rekonstruktion mit regionalem Gewebe",
           "oncesi": {"etiket": "Vor der Operation", "tarih": "7. Januar 2008", "alt": "Hautkrebs auf dem Boden einer langjährigen sakralen Hidradenitis, Resektionsgrenzen markiert — vor der Operation"},
           "sonrasi": {"etiket": "Nach der Operation", "tarih": "7. Juli 2008", "alt": "Sakralregion nach Exzision und Rekonstruktion mit regionalem Gewebe, abgeheilt — nach der Operation"}}]},
  "ru": {"baslik": "Гидраденит: до и после операции", "aciklama": "Наши пациенты до и после операции.",
         "konu": "Гнойный гидраденит",
         "vakalar": [
          {"ad": "Случай 1 · Запущенный гидраденит подмышечной области", "islem": "Широкое иссечение и реконструкция",
           "oncesi": {"etiket": "До операции", "tarih": "15 октября 2015 г.", "alt": "Запущенный гнойный гидраденит подмышечной области: отёк, абсцессы и свищевые ходы — до операции"},
           "sonrasi": {"etiket": "После операции", "tarih": "29 октября 2016 г.", "alt": "Подмышечная область после операции по поводу гидраденита: поражённая зона удалена и восстановлена"}},
          {"ad": "Случай 2 · Рак кожи на фоне гидраденита крестцовой области", "islem": "Иссечение и реконструкция местными тканями",
           "oncesi": {"etiket": "До операции", "tarih": "7 января 2008 г.", "alt": "Рак кожи на фоне длительного гидраденита крестцовой области, границы иссечения отмечены — до операции"},
           "sonrasi": {"etiket": "После операции", "tarih": "7 июля 2008 г.", "alt": "Крестцовая область после иссечения и реконструкции местными тканями — после операции"}}]},
  "ar": {"baslik": "التهاب الغدد العرقية القيحي: قبل الجراحة وبعدها", "aciklama": "مرضانا قبل الجراحة وبعدها.",
         "konu": "التهاب الغدد العرقية القيحي",
         "vakalar": [
          {"ad": "الحالة 1 · التهاب الغدد العرقية القيحي المتقدم في الإبط", "islem": "استئصال واسع وترميم",
           "oncesi": {"etiket": "قبل الجراحة", "tarih": "15 أكتوبر 2015", "alt": "التهاب الغدد العرقية القيحي المتقدم في الإبط: تورم وخراجات وأنفاق مفرزة — قبل الجراحة"},
           "sonrasi": {"etiket": "بعد الجراحة", "tarih": "29 أكتوبر 2016", "alt": "الإبط بعد جراحة التهاب الغدد العرقية: أُزيلت المنطقة المصابة ورُمّمت والتأم الجرح"}},
          {"ad": "الحالة 2 · سرطان جلد نشأ على أرضية التهاب الغدد العرقية في المنطقة العجزية", "islem": "استئصال وترميم بأنسجة موضعية",
           "oncesi": {"etiket": "قبل الجراحة", "tarih": "7 يناير 2008", "alt": "سرطان جلد على أرضية التهاب مزمن للغدد العرقية في المنطقة العجزية مع تحديد حدود الاستئصال — قبل الجراحة"},
           "sonrasi": {"etiket": "بعد الجراحة", "tarih": "7 يوليو 2008", "alt": "المنطقة العجزية بعد الاستئصال والترميم بأنسجة موضعية — بعد الجراحة"}}]},
 },

 "bacakta-lenfodem": {
  "en": {"baslik": "Leg lymphedema: before and after surgery",
         "aciklama": "Before and after surgery in our patients.",
         "konu": "Lymphedema of the leg (lower limb lymphedema)",
         "vakalar": [
          {"ad": "Case 1 · Advanced Lymphedema of the Left Leg After Gynecological Cancer Surgery and Radiotherapy",
           "oncesi": {"etiket": "Before surgery", "tarih": "23 January 2023",
                      "alt": "Advanced leg lymphedema: marked swelling and skin folds from knee to ankle — before surgery"},
           "sonrasi": {"etiket": "After surgery", "tarih": "28 October 2024",
                       "alt": "Leg lymphedema after surgery: reduced leg volume with clearer knee and calf contours"}},
          {"ad": "Case 2 · Primary Lymphedema of the Left Leg",
           "oncesi": {"etiket": "Before surgery", "tarih": "5 October 2026",
                      "alt": "Primary lymphedema of the left leg: swelling from below the knee to the top of the foot with an ankle skin fold — before surgery, both legs from the front"},
           "sonrasi": {"etiket": "After surgery", "tarih": "24 November 2026",
                       "alt": "Primary lymphedema of the left leg after surgery: less swelling at the ankle and top of the foot — both legs from the front"}}]},
  "de": {"baslik": "Lymphödem des Beins: vor und nach der Operation",
         "aciklama": "Unsere Patientinnen und Patienten vor und nach der Operation.",
         "konu": "Lymphödem des Beins (Lymphödem der unteren Extremität)",
         "vakalar": [
          {"ad": "Fall 1 · Fortgeschrittenes Lymphödem des linken Beins nach gynäkologischer Krebsoperation und Strahlentherapie",
           "oncesi": {"etiket": "Vor der Operation", "tarih": "23. Januar 2023",
                      "alt": "Fortgeschrittenes Beinlymphödem: deutliche Schwellung und Hautfalten vom Knie bis zum Knöchel — vor der Operation"},
           "sonrasi": {"etiket": "Nach der Operation", "tarih": "28. Oktober 2024",
                       "alt": "Beinlymphödem nach der Operation: geringeres Beinvolumen, deutlichere Knie- und Wadenkontur"}},
          {"ad": "Fall 2 · Primäres Lymphödem des linken Beins",
           "oncesi": {"etiket": "Vor der Operation", "tarih": "5. Oktober 2026",
                      "alt": "Primäres Lymphödem des linken Beins: Schwellung vom Unterschenkel bis zum Fußrücken mit Hautfalte am Knöchel — vor der Operation, beide Beine von vorn"},
           "sonrasi": {"etiket": "Nach der Operation", "tarih": "24. November 2026",
                       "alt": "Primäres Lymphödem des linken Beins nach der Operation: geringere Schwellung an Knöchel und Fußrücken — beide Beine von vorn"}}]},
  "ru": {"baslik": "Лимфедема ноги: до и после операции",
         "aciklama": "Наши пациенты до и после операции.",
         "konu": "Лимфедема ноги (лимфедема нижней конечности)",
         "vakalar": [
          {"ad": "Случай 1 · Запущенная лимфедема левой ноги после операции по поводу гинекологического рака и лучевой терапии",
           "oncesi": {"etiket": "До операции", "tarih": "23 января 2023 г.",
                      "alt": "Запущенная лимфедема ноги: выраженный отёк и кожные складки от колена до лодыжки — до операции"},
           "sonrasi": {"etiket": "После операции", "tarih": "28 октября 2024 г.",
                       "alt": "Лимфедема ноги после операции: уменьшение объёма ноги, более чёткие контуры колена и голени"}},
          {"ad": "Случай 2 · Первичная лимфедема левой ноги",
           "oncesi": {"etiket": "До операции", "tarih": "5 октября 2026 г.",
                      "alt": "Первичная лимфедема левой ноги: отёк от голени до тыла стопы, складка в области лодыжки — до операции, обе ноги спереди"},
           "sonrasi": {"etiket": "После операции", "tarih": "24 ноября 2026 г.",
                       "alt": "Первичная лимфедема левой ноги после операции: уменьшение отёка в области лодыжки и тыла стопы — обе ноги спереди"}}]},
  "ar": {"baslik": "الوذمة اللمفية في الساق: قبل الجراحة وبعدها",
         "aciklama": "مرضانا قبل الجراحة وبعدها.",
         "konu": "الوذمة اللمفية في الساق (الطرف السفلي)",
         "vakalar": [
          {"ad": "الحالة 1 · وذمة لمفية متقدمة في الساق اليسرى بعد جراحة سرطان نسائي وعلاج إشعاعي",
           "oncesi": {"etiket": "قبل الجراحة", "tarih": "23 يناير 2023",
                      "alt": "وذمة لمفية متقدمة في الساق: تورم واضح وطيات جلدية من الركبة إلى الكاحل — قبل الجراحة"},
           "sonrasi": {"etiket": "بعد الجراحة", "tarih": "28 أكتوبر 2024",
                       "alt": "الوذمة اللمفية في الساق بعد الجراحة: انخفاض حجم الساق ووضوح حدود الركبة وربلة الساق"}},
          {"ad": "الحالة 2 · وذمة لمفية أولية في الساق اليسرى",
           "oncesi": {"etiket": "قبل الجراحة", "tarih": "5 أكتوبر 2026",
                      "alt": "وذمة لمفية أولية في الساق اليسرى: تورم من أسفل الركبة حتى ظهر القدم مع طية عند الكاحل — قبل الجراحة، الساقان من الأمام"},
           "sonrasi": {"etiket": "بعد الجراحة", "tarih": "24 نوفمبر 2026",
                       "alt": "وذمة لمفية أولية في الساق اليسرى بعد الجراحة: تراجع التورم عند الكاحل وظهر القدم — الساقان من الأمام"}}]},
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
            for _f in ("ad", "islem"):
                if _f in tvv:
                    nv[_f] = tvv[_f]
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

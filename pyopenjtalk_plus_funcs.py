"""مولّد تلقائياً — مكتبة pyopenjtalk_plus لـ APL.

مكتبة pyopenjtalk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyopenjtalk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYOPENJTALK_PLUS_FUNCS = {
    "بيوبينجتالك_أنواع_JP_كومون_مابينج_ينتري": "pyopenjtalk.types.JPCommonMappingEntry",
    "بيوبينجتالك_أنواع_NJD_فيتور": "pyopenjtalk.types.NJDFeature",
    "بيوبينجتالك_أنواع_بروسوديك_فون": "pyopenjtalk.types.ProsodicPhone",
    "بيوبينجتالك_أنواع_بروسوديك_ماركير": "pyopenjtalk.types.ProsodicMarker",
    "بيوبينجتالك_أنواع_سورفاك_بروسودي_مابينج": "pyopenjtalk.types.SurfaceProsodyMapping",
    "بيوبينجتالك_أنواع_سورفاك_فونيم_مابينج": "pyopenjtalk.types.SurfacePhonemeMapping",
    "بيوبينجتالك_أنواع_مي_كاب_N_بيست_مسار": "pyopenjtalk.types.MeCabNBestPath",
    "بيوبينجتالك_أنواع_مي_كاب_لاتيك_كانديدات": "pyopenjtalk.types.MeCabLatticeCandidate",
    "بيوبينجتالك_أنواع_مي_كاب_مورف": "pyopenjtalk.types.MeCabMorph",
    "بيوبينجتالك_أنواع_وسير_ديكتيوناري_ينتري": "pyopenjtalk.types.UserDictionaryEntry",
    "بيوبينجتالك_ابلي_بوستبروسيسينج": "pyopenjtalk.apply_postprocessing",
    "بيوبينجتالك_بريسيرف_ناون_اكسينت": "pyopenjtalk.preserve_noun_accent",
    "بيوبينجتالك_بويلد_ميكاب_ديكتيوناري": "pyopenjtalk.build_mecab_dictionary",
    "بيوبينجتالك_تس": "pyopenjtalk.tts",
    "بيوبينجتالك_تسقيومي_أنواع_ريدينج_اناليسيس": "pyopenjtalk.tsqyomi.types.ReadingAnalysis",
    "بيوبينجتالك_تسقيومي_أنواع_كانديدات_كونيكتيون": "pyopenjtalk.tsqyomi.types.CandidateConnection",
    "بيوبينجتالك_تسقيومي_أنواع_كانديدات_مسار": "pyopenjtalk.tsqyomi.types.CandidatePath",
    "بيوبينجتالك_تسقيومي_أنواع_كانديدات_نود": "pyopenjtalk.tsqyomi.types.CandidateNode",
    "بيوبينجتالك_تسقيومي_دياجنوستيكس_إيقاف_ريكوردينج": "pyopenjtalk.tsqyomi.diagnostics.stop_recording",
    "بيوبينجتالك_تسقيومي_دياجنوستيكس_بدء_ريكوردينج": "pyopenjtalk.tsqyomi.diagnostics.start_recording",
    "بيوبينجتالك_تسقيومي_دياجنوستيكس_تارجيت_دياجنوستيك": "pyopenjtalk.tsqyomi.diagnostics.TargetDiagnostic",
    "بيوبينجتالك_تسقيومي_دياجنوستيكس_ريباس_ريكوردينج_حرف_سبانس": "pyopenjtalk.tsqyomi.diagnostics.rebase_recording_char_spans",
    "بيوبينجتالك_تسقيومي_دياجنوستيكس_ريكورد": "pyopenjtalk.tsqyomi.diagnostics.record",
    "بيوبينجتالك_تسقيومي_دياجنوستيكس_ريكورد_عدد": "pyopenjtalk.tsqyomi.diagnostics.record_count",
    "بيوبينجتالك_تسقيومي_دياجنوستيكس_ريماب_ريكوردينج_حرف_سبانس": "pyopenjtalk.tsqyomi.diagnostics.remap_recording_char_spans",
    "بيوبينجتالك_تسقيومي_دياجنوستيكس_هل_ريكوردينج": "pyopenjtalk.tsqyomi.diagnostics.is_recording",
    "بيوبينجتالك_تسقيومي_موديل_تارجيت_نافذة_وفيرفلو_خطأ": "pyopenjtalk.tsqyomi.model.TargetWindowOverflowError",
    "بيوبينجتالك_تسقيومي_موديل_تسقيومي_موديل": "pyopenjtalk.tsqyomi.model.TsqyomiModel",
    "بيوبينجتالك_تسقيومي_موديل_تسقيومي_موديل_بريديكت": "pyopenjtalk.tsqyomi.model.TsqyomiModel.predict",
    "بيوبينجتالك_تسقيومي_موديل_تسقيومي_موديل_فاليدات_ونكس_كونتراكت": "pyopenjtalk.tsqyomi.model.TsqyomiModel.validate_onnx_contract",
    "بيوبينجتالك_تسقيومي_موديل_تسقيومي_ميتاداتا": "pyopenjtalk.tsqyomi.model.TsqyomiMetadata",
    "بيوبينجتالك_تسقيومي_موديل_تسقيومي_ميتاداتا_حمّل": "pyopenjtalk.tsqyomi.model.TsqyomiMetadata.load",
    "بيوبينجتالك_تسقيومي_موديل_تسقيومي_ميتاداتا_فاليدات_ريدينج_كلاسيس": "pyopenjtalk.tsqyomi.model.TsqyomiMetadata.validate_reading_classes",
    "بيوبينجتالك_تسقيومي_موديل_تسقيومي_ميتاداتا_موديل_بوست_ينيت": "pyopenjtalk.tsqyomi.model.TsqyomiMetadata.model_post_init",
    "بيوبينجتالك_تسقيومي_موديل_جلب_لوديد_موديل": "pyopenjtalk.tsqyomi.model.get_loaded_model",
    "بيوبينجتالك_تسقيومي_موديل_حمّل_موديل": "pyopenjtalk.tsqyomi.model.load_model",
    "بيوبينجتالك_تسقيومي_موديل_ريدينج_بريديكتيون": "pyopenjtalk.tsqyomi.model.ReadingPrediction",
    "بيوبينجتالك_تسقيومي_موديل_ريدينج_تارجيت": "pyopenjtalk.tsqyomi.model.ReadingTarget",
    "بيوبينجتالك_تسقيومي_موديل_هل_موديل_لوديد": "pyopenjtalk.tsqyomi.model.is_model_loaded",
    "بيوبينجتالك_تسقيومي_موديل_ونلود_موديل": "pyopenjtalk.tsqyomi.model.unload_model",
    "بيوبينجتالك_تسقيومي_ينفيرينك_سيليكت_ميكاب_فيتوريس_ويث_تسقيومي": "pyopenjtalk.tsqyomi.inference.select_mecab_features_with_tsqyomi",
    "بيوبينجتالك_تسقيومي_ينفيرينك_كانونيكاليز_برونونسياتيون": "pyopenjtalk.tsqyomi.inference.canonicalize_pronunciation",
    "بيوبينجتالك_ج_2_ب": "pyopenjtalk.g2p",
    "بيوبينجتالك_ج_2_ب_بروسودي": "pyopenjtalk.g2p_prosody",
    "بيوبينجتالك_ج_2_ب_مابينج": "pyopenjtalk.g2p_mapping",
    "بيوبينجتالك_ج_2_ب_مابينج_بروسودي": "pyopenjtalk.g2p_mapping_prosody",
    "بيوبينجتالك_حدّث_جلوبال_جتالك_ويث_وسير_قاموس": "pyopenjtalk.update_global_jtalk_with_user_dict",
    "بيوبينجتالك_حمّل_مارين_موديل": "pyopenjtalk.load_marine_model",
    "بيوبينجتالك_سينثيسيز": "pyopenjtalk.synthesize",
    "بيوبينجتالك_شغّل_فرونتيند": "pyopenjtalk.run_frontend",
    "بيوبينجتالك_شغّل_فرونتيند_ديتيليد": "pyopenjtalk.run_frontend_detailed",
    "بيوبينجتالك_شغّل_ميكاب": "pyopenjtalk.run_mecab",
    "بيوبينجتالك_شغّل_ميكاب_ديتيليد": "pyopenjtalk.run_mecab_detailed",
    "بيوبينجتالك_شغّل_ميكاب_نبيست_فيتوريس": "pyopenjtalk.run_mecab_nbest_features",
    "بيوبينجتالك_شغّل_نجد_فروم_ميكاب": "pyopenjtalk.run_njd_from_mecab",
    "بيوبينجتالك_ماك_فونيم_مابينج": "pyopenjtalk.make_phoneme_mapping",
    "بيوبينجتالك_ماك_لابيل": "pyopenjtalk.make_label",
    "بيوبينجتالك_موديفي_فيلير_اكسينت": "pyopenjtalk.modify_filler_accent",
    "بيوبينجتالك_ميكاب_قاموس_فهرس": "pyopenjtalk.mecab_dict_index",
    "بيوبينجتالك_هتسينجين_HTS_ينجين": "pyopenjtalk.htsengine.HTSEngine",
    "بيوبينجتالك_هتسينجين_HTS_ينجين_أضف_هالف_تون": "pyopenjtalk.htsengine.HTSEngine.add_half_tone",
    "بيوبينجتالك_هتسينجين_HTS_ينجين_امسح": "pyopenjtalk.htsengine.HTSEngine.clear",
    "بيوبينجتالك_هتسينجين_HTS_ينجين_جلب_جينيراتيد_سبيتش": "pyopenjtalk.htsengine.HTSEngine.get_generated_speech",
    "بيوبينجتالك_هتسينجين_HTS_ينجين_جلب_سامبلينج_فريكوينسي": "pyopenjtalk.htsengine.HTSEngine.get_sampling_frequency",
    "بيوبينجتالك_هتسينجين_HTS_ينجين_جلب_فبيريود": "pyopenjtalk.htsengine.HTSEngine.get_fperiod",
    "بيوبينجتالك_هتسينجين_HTS_ينجين_جلب_فولكونتيكست_لابيل_فورمات": "pyopenjtalk.htsengine.HTSEngine.get_fullcontext_label_format",
    "بيوبينجتالك_هتسينجين_HTS_ينجين_حمّل": "pyopenjtalk.htsengine.HTSEngine.load",
    "بيوبينجتالك_هتسينجين_HTS_ينجين_ريفريش": "pyopenjtalk.htsengine.HTSEngine.refresh",
    "بيوبينجتالك_هتسينجين_HTS_ينجين_سينثيسيز": "pyopenjtalk.htsengine.HTSEngine.synthesize",
    "بيوبينجتالك_هتسينجين_HTS_ينجين_سينثيسيز_فروم_سترينجس": "pyopenjtalk.htsengine.HTSEngine.synthesize_from_strings",
    "بيوبينجتالك_هتسينجين_HTS_ينجين_ضبط_سبيد": "pyopenjtalk.htsengine.HTSEngine.set_speed",
    "بيوبينجتالك_وبينجتالك_افتح_J_تالك": "pyopenjtalk.openjtalk.OpenJTalk",
    "بيوبينجتالك_وبينجتالك_افتح_J_تالك_اناليز_ميكاب_كانديداتيس": "pyopenjtalk.openjtalk.OpenJTalk.analyze_mecab_candidates",
    "بيوبينجتالك_وبينجتالك_افتح_J_تالك_ج_2_ب": "pyopenjtalk.openjtalk.OpenJTalk.g2p",
    "بيوبينجتالك_وبينجتالك_افتح_J_تالك_شغّل_فرونتيند": "pyopenjtalk.openjtalk.OpenJTalk.run_frontend",
    "بيوبينجتالك_وبينجتالك_افتح_J_تالك_شغّل_فرونتيند_ديتيليد": "pyopenjtalk.openjtalk.OpenJTalk.run_frontend_detailed",
    "بيوبينجتالك_وبينجتالك_افتح_J_تالك_شغّل_ميكاب": "pyopenjtalk.openjtalk.OpenJTalk.run_mecab",
    "بيوبينجتالك_وبينجتالك_افتح_J_تالك_شغّل_ميكاب_ديتيليد": "pyopenjtalk.openjtalk.OpenJTalk.run_mecab_detailed",
    "بيوبينجتالك_وبينجتالك_افتح_J_تالك_شغّل_ميكاب_نبيست_فيتوريس": "pyopenjtalk.openjtalk.OpenJTalk.run_mecab_nbest_features",
    "بيوبينجتالك_وبينجتالك_افتح_J_تالك_شغّل_نجد_فروم_ميكاب": "pyopenjtalk.openjtalk.OpenJTalk.run_njd_from_mecab",
    "بيوبينجتالك_وبينجتالك_افتح_J_تالك_ضبط_ونفويسيد_فويل": "pyopenjtalk.openjtalk.OpenJTalk.set_unvoiced_vowel",
    "بيوبينجتالك_وبينجتالك_افتح_J_تالك_ماك_فونيم_مابينج": "pyopenjtalk.openjtalk.OpenJTalk.make_phoneme_mapping",
    "بيوبينجتالك_وبينجتالك_افتح_J_تالك_ماك_لابيل": "pyopenjtalk.openjtalk.OpenJTalk.make_label",
    "بيوبينجتالك_وبينجتالك_افتح_J_تالك_نورماليز_فور_ميكاب": "pyopenjtalk.openjtalk.OpenJTalk.normalize_for_mecab",
    "بيوبينجتالك_وبينجتالك_افتح_J_تالك_يكستراكت_فونيميس": "pyopenjtalk.openjtalk.OpenJTalk.extract_phonemes",
    "بيوبينجتالك_وتيلس_بروسيس_ودوري_فيتوريس": "pyopenjtalk.utils.process_odori_features",
    "بيوبينجتالك_وتيلس_بريديكت_ناني_ريدينج": "pyopenjtalk.utils.predict_nani_reading",
    "بيوبينجتالك_وتيلس_جلب_سوداتشي_توكينيزير": "pyopenjtalk.utils.get_sudachi_tokenizer",
    "بيوبينجتالك_وتيلس_ديتيكت_ودوري_ونيت": "pyopenjtalk.utils.detect_odori_unit",
    "بيوبينجتالك_وتيلس_ريتريت_اك_نوك": "pyopenjtalk.utils.retreat_acc_nuc",
    "بيوبينجتالك_وتيلس_ريفيرت_برون_إلى_اقرأ": "pyopenjtalk.utils.revert_pron_to_read",
    "بيوبينجتالك_وتيلس_سوبريس_وناتورال_اوكسيلياري_و_لونج_فويل": "pyopenjtalk.utils.suppress_unnatural_auxiliary_u_long_vowel",
    "بيوبينجتالك_وتيلس_سوداتشي_اناليز": "pyopenjtalk.utils.sudachi_analyze",
    "بيوبينجتالك_وتيلس_فيل_ميسينج_فيتور_أعلام": "pyopenjtalk.utils.fill_missing_feature_flags",
    "بيوبينجتالك_وتيلس_فيل_ميسينج_مورف_أعلام": "pyopenjtalk.utils.fill_missing_morph_flags",
    "بيوبينجتالك_وتيلس_قسّم_بريفيكس_اكسينت_فراس": "pyopenjtalk.utils.split_prefix_accent_phrase",
    "بيوبينجتالك_وتيلس_قسّم_كانا_مورا": "pyopenjtalk.utils.split_kana_mora",
    "بيوبينجتالك_وتيلس_موديفي_اك_بعد_تشينينج": "pyopenjtalk.utils.modify_acc_after_chaining",
    "بيوبينجتالك_وتيلس_موديفي_كانجي_يومي": "pyopenjtalk.utils.modify_kanji_yomi",
    "بيوبينجتالك_وتيلس_موديفي_ولد_بروفينك_يومي": "pyopenjtalk.utils.modify_old_province_yomi",
    "بيوبينجتالك_وتيلس_ميرج_نجد_مارين_فيتوريس": "pyopenjtalk.utils.merge_njd_marine_features",
    "بيوبينجتالك_وتيلس_نورماليز_رومان_نوميرالس": "pyopenjtalk.utils.normalize_roman_numerals",
    "بيوبينجتالك_وتيلس_نورماليز_نص": "pyopenjtalk.utils.normalize_text",
    "بيوبينجتالك_وتيلس_نورماليز_ونكنون_يتيجي": "pyopenjtalk.utils.normalize_unknown_itaiji",
    "بيوبينجتالك_وتيلس_نورماليز_يتيجي": "pyopenjtalk.utils.normalize_itaiji",
    "بيوبينجتالك_وتيلس_نورماليز_يو": "pyopenjtalk.utils.normalize_iu",
    "بيوبينجتالك_وتيلس_هل_هيغ_كونفيدينك_ناني_كونتيكست": "pyopenjtalk.utils.is_high_confidence_nani_context",
    "بيوبينجتالك_ونسيت_وسير_قاموس": "pyopenjtalk.unset_user_dict",
    "بيوبينجتالك_يستيمات_اكسينت": "pyopenjtalk.estimate_accent",
    "بيوبينجتالك_يكستراكت_فولكونتيكست": "pyopenjtalk.extract_fullcontext",
}

PYOPENJTALK_PLUS_CONSTS = {
    "بيوبينجتالك_OPEN_JTALK_DICT_DIR": "pyopenjtalk.OPEN_JTALK_DICT_DIR",
    "بيوبينجتالك_افتراضي_HTS_VOICE": "pyopenjtalk.DEFAULT_HTS_VOICE",
}

IMPORT_MODULES = ['pyopenjtalk', 'pyopenjtalk.htsengine', 'pyopenjtalk.openjtalk', 'pyopenjtalk.tsqyomi.diagnostics', 'pyopenjtalk.tsqyomi.inference', 'pyopenjtalk.tsqyomi.model', 'pyopenjtalk.tsqyomi.types', 'pyopenjtalk.types', 'pyopenjtalk.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pyopenjtalk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYOPENJTALK_PLUS_HELP = [
    "# pyopenjtalk_plus - مكتبة pyopenjtalk للغة APL",
]

_PYOPENJTALK_PLUS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyopenjtalk_plus_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYOPENJTALK_PLUS_CONSTS:
        return PYOPENJTALK_PLUS_CONSTS[word]
    if word in PYOPENJTALK_PLUS_FUNCS:
        return PYOPENJTALK_PLUS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYOPENJTALK_PLUS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYOPENJTALK_PLUS_TOKEN.sub(_pyopenjtalk_plus_replace, text)

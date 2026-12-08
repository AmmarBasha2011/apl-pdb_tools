"""مولّد تلقائياً — مكتبة pdb_tools لـ APL.

مكتبة pdbtools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pdbtools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PDB_TOOLS_FUNCS = {
    "بدبتولس_بدب_ب_تشيك_ينبوت": "pdbtools.pdb_b.check_input",
    "بدبتولس_بدب_ب_حشو_سطر": "pdbtools.pdb_b.pad_line",
    "بدبتولس_بدب_ب_شغّل": "pdbtools.pdb_b.run",
    "بدبتولس_بدب_ب_مين": "pdbtools.pdb_b.main",
    "بدبتولس_بدب_تشكينسيمبل_تشيك_ينبوت": "pdbtools.pdb_chkensemble.check_input",
    "بدبتولس_بدب_تشكينسيمبل_شغّل": "pdbtools.pdb_chkensemble.run",
    "بدبتولس_بدب_تشكينسيمبل_مين": "pdbtools.pdb_chkensemble.main",
    "بدبتولس_بدب_تشينبوس_تشيك_ينبوت": "pdbtools.pdb_chainbows.check_input",
    "بدبتولس_بدب_تشينبوس_شغّل": "pdbtools.pdb_chainbows.run",
    "بدبتولس_بدب_تشينبوس_مين": "pdbtools.pdb_chainbows.main",
    "بدبتولس_بدب_تشينكسيج_تشيك_ينبوت": "pdbtools.pdb_chainxseg.check_input",
    "بدبتولس_بدب_تشينكسيج_حشو_سطر": "pdbtools.pdb_chainxseg.pad_line",
    "بدبتولس_بدب_تشينكسيج_شغّل": "pdbtools.pdb_chainxseg.run",
    "بدبتولس_بدب_تشينكسيج_مين": "pdbtools.pdb_chainxseg.main",
    "بدبتولس_بدب_توسيف_تشيك_ينبوت": "pdbtools.pdb_tocif.check_input",
    "بدبتولس_بدب_توسيف_حشو_سطر": "pdbtools.pdb_tocif.pad_line",
    "بدبتولس_بدب_توسيف_شغّل": "pdbtools.pdb_tocif.run",
    "بدبتولس_بدب_توسيف_مين": "pdbtools.pdb_tocif.main",
    "بدبتولس_بدب_توفاستا_تشيك_ينبوت": "pdbtools.pdb_tofasta.check_input",
    "بدبتولس_بدب_توفاستا_شغّل": "pdbtools.pdb_tofasta.run",
    "بدبتولس_بدب_توفاستا_مين": "pdbtools.pdb_tofasta.main",
    "بدبتولس_بدب_تيدي_تشيك_ينبوت": "pdbtools.pdb_tidy.check_input",
    "بدبتولس_بدب_تيدي_ديكود_بور": "pdbtools.pdb_tidy.decode_pure",
    "بدبتولس_بدب_تيدي_شغّل": "pdbtools.pdb_tidy.run",
    "بدبتولس_بدب_تيدي_مين": "pdbtools.pdb_tidy.main",
    "بدبتولس_بدب_تيدي_هي_36_ديكود": "pdbtools.pdb_tidy.hy36decode",
    "بدبتولس_بدب_تيدي_هي_36_ينكود": "pdbtools.pdb_tidy.hy36encode",
    "بدبتولس_بدب_تيدي_ينكود_بور": "pdbtools.pdb_tidy.encode_pure",
    "بدبتولس_بدب_جاب_تشيك_ينبوت": "pdbtools.pdb_gap.check_input",
    "بدبتولس_بدب_جاب_شغّل": "pdbtools.pdb_gap.run",
    "بدبتولس_بدب_جاب_مين": "pdbtools.pdb_gap.main",
    "بدبتولس_بدب_ديلتشين_تشيك_ينبوت": "pdbtools.pdb_delchain.check_input",
    "بدبتولس_بدب_ديلتشين_شغّل": "pdbtools.pdb_delchain.run",
    "بدبتولس_بدب_ديلتشين_مين": "pdbtools.pdb_delchain.main",
    "بدبتولس_بدب_ديلريس_تشيك_ينبوت": "pdbtools.pdb_delres.check_input",
    "بدبتولس_بدب_ديلريس_شغّل": "pdbtools.pdb_delres.run",
    "بدبتولس_بدب_ديلريس_مين": "pdbtools.pdb_delres.main",
    "بدبتولس_بدب_ديلريسنام_تشيك_ينبوت": "pdbtools.pdb_delresname.check_input",
    "بدبتولس_بدب_ديلريسنام_شغّل": "pdbtools.pdb_delresname.run",
    "بدبتولس_بدب_ديلريسنام_مين": "pdbtools.pdb_delresname.main",
    "بدبتولس_بدب_ديلهيتاتم_تشيك_ينبوت": "pdbtools.pdb_delhetatm.check_input",
    "بدبتولس_بدب_ديلهيتاتم_شغّل": "pdbtools.pdb_delhetatm.run",
    "بدبتولس_بدب_ديلهيتاتم_مين": "pdbtools.pdb_delhetatm.main",
    "بدبتولس_بدب_ديليليم_تشيك_ينبوت": "pdbtools.pdb_delelem.check_input",
    "بدبتولس_بدب_ديليليم_شغّل": "pdbtools.pdb_delelem.run",
    "بدبتولس_بدب_ديليليم_مين": "pdbtools.pdb_delelem.main",
    "بدبتولس_بدب_ديلينسيرتيون_سيمبليفورمات": "pdbtools.pdb_delinsertion.simpleformat",
    "بدبتولس_بدب_ديلينسيرتيون_مين": "pdbtools.pdb_delinsertion.main",
    "بدبتولس_بدب_رأس_تشيك_ينبوت": "pdbtools.pdb_head.check_input",
    "بدبتولس_بدب_رأس_حشو_سطر": "pdbtools.pdb_head.pad_line",
    "بدبتولس_بدب_رأس_شغّل": "pdbtools.pdb_head.run",
    "بدبتولس_بدب_رأس_مين": "pdbtools.pdb_head.main",
    "بدبتولس_بدب_ربلتشين_تشيك_ينبوت": "pdbtools.pdb_rplchain.check_input",
    "بدبتولس_بدب_ربلتشين_شغّل": "pdbtools.pdb_rplchain.run",
    "بدبتولس_بدب_ربلتشين_مين": "pdbtools.pdb_rplchain.main",
    "بدبتولس_بدب_ربلريسنام_تشيك_ينبوت": "pdbtools.pdb_rplresname.check_input",
    "بدبتولس_بدب_ربلريسنام_شغّل": "pdbtools.pdb_rplresname.run",
    "بدبتولس_بدب_ربلريسنام_مين": "pdbtools.pdb_rplresname.main",
    "بدبتولس_بدب_رتّب_تشيك_ينبوت": "pdbtools.pdb_sort.check_input",
    "بدبتولس_بدب_رتّب_شغّل": "pdbtools.pdb_sort.run",
    "بدبتولس_بدب_رتّب_مين": "pdbtools.pdb_sort.main",
    "بدبتولس_بدب_ريتوم_تشيك_ينبوت": "pdbtools.pdb_reatom.check_input",
    "بدبتولس_بدب_ريتوم_شغّل": "pdbtools.pdb_reatom.run",
    "بدبتولس_بدب_ريتوم_مين": "pdbtools.pdb_reatom.main",
    "بدبتولس_بدب_ريتوم_هي_36_ينكود": "pdbtools.pdb_reatom.hy36encode",
    "بدبتولس_بدب_ريتوم_ينكود_بور": "pdbtools.pdb_reatom.encode_pure",
    "بدبتولس_بدب_ريريس_تشيك_ينبوت": "pdbtools.pdb_reres.check_input",
    "بدبتولس_بدب_ريريس_حشو_سطر": "pdbtools.pdb_reres.pad_line",
    "بدبتولس_بدب_ريريس_شغّل": "pdbtools.pdb_reres.run",
    "بدبتولس_بدب_ريريس_مين": "pdbtools.pdb_reres.main",
    "بدبتولس_بدب_سبليتسيج_تشيك_ينبوت": "pdbtools.pdb_splitseg.check_input",
    "بدبتولس_بدب_سبليتسيج_شغّل": "pdbtools.pdb_splitseg.run",
    "بدبتولس_بدب_سبليتسيج_مين": "pdbtools.pdb_splitseg.main",
    "بدبتولس_بدب_سبليتشين_تشيك_ينبوت": "pdbtools.pdb_splitchain.check_input",
    "بدبتولس_بدب_سبليتشين_شغّل": "pdbtools.pdb_splitchain.run",
    "بدبتولس_بدب_سبليتشين_مين": "pdbtools.pdb_splitchain.main",
    "بدبتولس_بدب_سبليتموديل_تشيك_ينبوت": "pdbtools.pdb_splitmodel.check_input",
    "بدبتولس_بدب_سبليتموديل_شغّل": "pdbtools.pdb_splitmodel.run",
    "بدبتولس_بدب_سبليتموديل_مين": "pdbtools.pdb_splitmodel.main",
    "بدبتولس_بدب_سلسلة_تشيك_ينبوت": "pdbtools.pdb_chain.check_input",
    "بدبتولس_بدب_سلسلة_حشو_سطر": "pdbtools.pdb_chain.pad_line",
    "بدبتولس_بدب_سلسلة_شغّل": "pdbtools.pdb_chain.run",
    "بدبتولس_بدب_سلسلة_مين": "pdbtools.pdb_chain.main",
    "بدبتولس_بدب_سيج_تشيك_ينبوت": "pdbtools.pdb_seg.check_input",
    "بدبتولس_بدب_سيج_حشو_سطر": "pdbtools.pdb_seg.pad_line",
    "بدبتولس_بدب_سيج_شغّل": "pdbtools.pdb_seg.run",
    "بدبتولس_بدب_سيج_مين": "pdbtools.pdb_seg.main",
    "بدبتولس_بدب_سيجكستشين_تشيك_ينبوت": "pdbtools.pdb_segxchain.check_input",
    "بدبتولس_بدب_سيجكستشين_حشو_سطر": "pdbtools.pdb_segxchain.pad_line",
    "بدبتولس_بدب_سيجكستشين_شغّل": "pdbtools.pdb_segxchain.run",
    "بدبتولس_بدب_سيجكستشين_مين": "pdbtools.pdb_segxchain.main",
    "بدبتولس_بدب_سيلاتوم_تشيك_ينبوت": "pdbtools.pdb_selatom.check_input",
    "بدبتولس_بدب_سيلاتوم_شغّل": "pdbtools.pdb_selatom.run",
    "بدبتولس_بدب_سيلاتوم_مين": "pdbtools.pdb_selatom.main",
    "بدبتولس_بدب_سيلالتلوك_بارتيال_التلوك": "pdbtools.pdb_selaltloc.partial_altloc",
    "بدبتولس_بدب_سيلالتلوك_تشيك_ينبوت": "pdbtools.pdb_selaltloc.check_input",
    "بدبتولس_بدب_سيلالتلوك_سيليكت_التلوك": "pdbtools.pdb_selaltloc.select_altloc",
    "بدبتولس_بدب_سيلالتلوك_سيليكت_حسب_التلوك": "pdbtools.pdb_selaltloc.select_by_altloc",
    "بدبتولس_بدب_سيلالتلوك_سيليكت_حسب_وكوبانسي": "pdbtools.pdb_selaltloc.select_by_occupancy",
    "بدبتولس_بدب_سيلالتلوك_شغّل": "pdbtools.pdb_selaltloc.run",
    "بدبتولس_بدب_سيلالتلوك_فلوش_ريسلوك": "pdbtools.pdb_selaltloc.flush_resloc",
    "بدبتولس_بدب_سيلالتلوك_فلوش_ريسلوك_وك": "pdbtools.pdb_selaltloc.flush_resloc_occ",
    "بدبتولس_بدب_سيلالتلوك_فلوش_ريسلوك_وك_سام_ريسيدوي": "pdbtools.pdb_selaltloc.flush_resloc_occ_same_residue",
    "بدبتولس_بدب_سيلالتلوك_فلوش_ريسلوك_يد_سام_ريسيدوي": "pdbtools.pdb_selaltloc.flush_resloc_id_same_residue",
    "بدبتولس_بدب_سيلالتلوك_كل_سام_ريسيدوي": "pdbtools.pdb_selaltloc.all_same_residue",
    "بدبتولس_بدب_سيلالتلوك_مين": "pdbtools.pdb_selaltloc.main",
    "بدبتولس_بدب_سيلالتلوك_هل_انوثير_التلوك_جمّع": "pdbtools.pdb_selaltloc.is_another_altloc_group",
    "بدبتولس_بدب_سيلتشين_تشيك_ينبوت": "pdbtools.pdb_selchain.check_input",
    "بدبتولس_بدب_سيلتشين_شغّل": "pdbtools.pdb_selchain.run",
    "بدبتولس_بدب_سيلتشين_مين": "pdbtools.pdb_selchain.main",
    "بدبتولس_بدب_سيلريس_تشيك_ينبوت": "pdbtools.pdb_selres.check_input",
    "بدبتولس_بدب_سيلريس_شغّل": "pdbtools.pdb_selres.run",
    "بدبتولس_بدب_سيلريس_مين": "pdbtools.pdb_selres.main",
    "بدبتولس_بدب_سيلريسنام_تشيك_ينبوت": "pdbtools.pdb_selresname.check_input",
    "بدبتولس_بدب_سيلريسنام_شغّل": "pdbtools.pdb_selresname.run",
    "بدبتولس_بدب_سيلريسنام_مين": "pdbtools.pdb_selresname.main",
    "بدبتولس_بدب_سيلسيج_تشيك_ينبوت": "pdbtools.pdb_selseg.check_input",
    "بدبتولس_بدب_سيلسيج_شغّل": "pdbtools.pdb_selseg.run",
    "بدبتولس_بدب_سيلسيج_مين": "pdbtools.pdb_selseg.main",
    "بدبتولس_بدب_سيلموديل_تشيك_ينبوت": "pdbtools.pdb_selmodel.check_input",
    "بدبتولس_بدب_سيلموديل_شغّل": "pdbtools.pdb_selmodel.run",
    "بدبتولس_بدب_سيلموديل_مين": "pdbtools.pdb_selmodel.main",
    "بدبتولس_بدب_سيلهيتاتم_تشيك_ينبوت": "pdbtools.pdb_selhetatm.check_input",
    "بدبتولس_بدب_سيلهيتاتم_شغّل": "pdbtools.pdb_selhetatm.run",
    "بدبتولس_بدب_سيلهيتاتم_مين": "pdbtools.pdb_selhetatm.main",
    "بدبتولس_بدب_سيليليم_تشيك_ينبوت": "pdbtools.pdb_selelem.check_input",
    "بدبتولس_بدب_سيليليم_شغّل": "pdbtools.pdb_selelem.run",
    "بدبتولس_بدب_سيليليم_مين": "pdbtools.pdb_selelem.main",
    "بدبتولس_بدب_شيفتريس_تشيك_ينبوت": "pdbtools.pdb_shiftres.check_input",
    "بدبتولس_بدب_شيفتريس_شغّل": "pdbtools.pdb_shiftres.run",
    "بدبتولس_بدب_شيفتريس_مين": "pdbtools.pdb_shiftres.main",
    "بدبتولس_بدب_فاليدات_تشيك_ينبوت": "pdbtools.pdb_validate.check_input",
    "بدبتولس_بدب_فاليدات_شغّل": "pdbtools.pdb_validate.run",
    "بدبتولس_بدب_فاليدات_مين": "pdbtools.pdb_validate.main",
    "بدبتولس_بدب_فرومسيف_تشيك_ينبوت": "pdbtools.pdb_fromcif.check_input",
    "بدبتولس_بدب_فرومسيف_شغّل": "pdbtools.pdb_fromcif.run",
    "بدبتولس_بدب_فرومسيف_مين": "pdbtools.pdb_fromcif.main",
    "بدبتولس_بدب_فرومسيف_هي_36_ينكود": "pdbtools.pdb_fromcif.hy36encode",
    "بدبتولس_بدب_فرومسيف_ينكود_بور": "pdbtools.pdb_fromcif.encode_pure",
    "بدبتولس_بدب_فيتش_تشيك_ينبوت": "pdbtools.pdb_fetch.check_input",
    "بدبتولس_بدب_فيتش_شغّل": "pdbtools.pdb_fetch.run",
    "بدبتولس_بدب_فيتش_مين": "pdbtools.pdb_fetch.main",
    "بدبتولس_بدب_فيكسينسيرت_تشيك_ينبوت": "pdbtools.pdb_fixinsert.check_input",
    "بدبتولس_بدب_فيكسينسيرت_شغّل": "pdbtools.pdb_fixinsert.run",
    "بدبتولس_بدب_فيكسينسيرت_مين": "pdbtools.pdb_fixinsert.main",
    "بدبتولس_بدب_كيبكورد_تشيك_ينبوت": "pdbtools.pdb_keepcoord.check_input",
    "بدبتولس_بدب_كيبكورد_شغّل": "pdbtools.pdb_keepcoord.run",
    "بدبتولس_بدب_كيبكورد_مين": "pdbtools.pdb_keepcoord.main",
    "بدبتولس_بدب_مكينسيمبل_تشيك_ينبوت": "pdbtools.pdb_mkensemble.check_input",
    "بدبتولس_بدب_مكينسيمبل_حشو_سطر": "pdbtools.pdb_mkensemble.pad_line",
    "بدبتولس_بدب_مكينسيمبل_شغّل": "pdbtools.pdb_mkensemble.run",
    "بدبتولس_بدب_مكينسيمبل_مين": "pdbtools.pdb_mkensemble.main",
    "بدبتولس_بدب_ميرج_تشيك_ينبوت": "pdbtools.pdb_merge.check_input",
    "بدبتولس_بدب_ميرج_شغّل": "pdbtools.pdb_merge.run",
    "بدبتولس_بدب_ميرج_مين": "pdbtools.pdb_merge.main",
    "بدبتولس_بدب_وك_تشيك_ينبوت": "pdbtools.pdb_occ.check_input",
    "بدبتولس_بدب_وك_تشيك_ينبوت_2": "pdbtools.pdb_wc.check_input",
    "بدبتولس_بدب_وك_شغّل": "pdbtools.pdb_occ.run",
    "بدبتولس_بدب_وك_شغّل_2": "pdbtools.pdb_wc.run",
    "بدبتولس_بدب_وك_مين": "pdbtools.pdb_occ.main",
    "بدبتولس_بدب_وك_مين_2": "pdbtools.pdb_wc.main",
    "بدبتولس_بدب_ونيقنام_تشيك_ينبوت": "pdbtools.pdb_uniqname.check_input",
    "بدبتولس_بدب_ونيقنام_شغّل": "pdbtools.pdb_uniqname.run",
    "بدبتولس_بدب_ونيقنام_مين": "pdbtools.pdb_uniqname.main",
    "بدبتولس_بدب_يليمينت_تشيك_ينبوت": "pdbtools.pdb_element.check_input",
    "بدبتولس_بدب_يليمينت_حشو_سطر": "pdbtools.pdb_element.pad_line",
    "بدبتولس_بدب_يليمينت_شغّل": "pdbtools.pdb_element.run",
    "بدبتولس_بدب_يليمينت_مين": "pdbtools.pdb_element.main",
    "بدبتولس_بدب_ينتيرسيكت_تشيك_ينبوت": "pdbtools.pdb_intersect.check_input",
    "بدبتولس_بدب_ينتيرسيكت_شغّل": "pdbtools.pdb_intersect.run",
    "بدبتولس_بدب_ينتيرسيكت_مين": "pdbtools.pdb_intersect.main",
}

PDB_TOOLS_CONSTS = {
    "بدبتولس_بدب_سبليتسيج_USAGE": "pdbtools.pdb_splitseg.USAGE",
    "بدبتولس_بدب_سبليتشين_USAGE": "pdbtools.pdb_splitchain.USAGE",
    "بدبتولس_بدب_سبليتموديل_USAGE": "pdbtools.pdb_splitmodel.USAGE",
    "بدبتولس_بدب_وك_USAGE": "pdbtools.pdb_wc.USAGE",
}

IMPORT_MODULES = ['pdbtools', 'pdbtools.pdb_b', 'pdbtools.pdb_chain', 'pdbtools.pdb_chainbows', 'pdbtools.pdb_chainxseg', 'pdbtools.pdb_chkensemble', 'pdbtools.pdb_delchain', 'pdbtools.pdb_delelem', 'pdbtools.pdb_delhetatm', 'pdbtools.pdb_delinsertion', 'pdbtools.pdb_delres', 'pdbtools.pdb_delresname', 'pdbtools.pdb_element', 'pdbtools.pdb_fetch', 'pdbtools.pdb_fixinsert', 'pdbtools.pdb_fromcif', 'pdbtools.pdb_gap', 'pdbtools.pdb_head', 'pdbtools.pdb_intersect', 'pdbtools.pdb_keepcoord', 'pdbtools.pdb_merge', 'pdbtools.pdb_mkensemble', 'pdbtools.pdb_occ', 'pdbtools.pdb_reatom', 'pdbtools.pdb_reres', 'pdbtools.pdb_rplchain', 'pdbtools.pdb_rplresname', 'pdbtools.pdb_seg', 'pdbtools.pdb_segxchain', 'pdbtools.pdb_selaltloc', 'pdbtools.pdb_selatom', 'pdbtools.pdb_selchain', 'pdbtools.pdb_selelem', 'pdbtools.pdb_selhetatm', 'pdbtools.pdb_selmodel', 'pdbtools.pdb_selres', 'pdbtools.pdb_selresname', 'pdbtools.pdb_selseg', 'pdbtools.pdb_shiftres', 'pdbtools.pdb_sort', 'pdbtools.pdb_splitchain', 'pdbtools.pdb_splitmodel', 'pdbtools.pdb_splitseg', 'pdbtools.pdb_tidy', 'pdbtools.pdb_tocif', 'pdbtools.pdb_tofasta', 'pdbtools.pdb_uniqname', 'pdbtools.pdb_validate', 'pdbtools.pdb_wc']
IMPORT_CHECK = r"(?<![\w.])(?:pdbtools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PDB_TOOLS_HELP = [
    "# pdb_tools - مكتبة pdbtools للغة APL",
]

_PDB_TOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pdb_tools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PDB_TOOLS_CONSTS:
        return PDB_TOOLS_CONSTS[word]
    if word in PDB_TOOLS_FUNCS:
        return PDB_TOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PDB_TOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PDB_TOOLS_TOKEN.sub(_pdb_tools_replace, text)

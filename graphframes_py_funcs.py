"""مولّد تلقائياً — مكتبة graphframes_py لـ APL.

مكتبة graphframes للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية graphframes، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GRAPHFRAMES_PY_FUNCS = {
    "جرافراميس_بج_بروبيرتي_جرافرام_بروبيرتي_جراف_فرام": "graphframes.pg.property_graphframe.PropertyGraphFrame",
    "جرافراميس_بج_بروبيرتي_جرافرام_بروبيرتي_جراف_فرام_إلى_جرافرام": "graphframes.pg.property_graphframe.PropertyGraphFrame.to_graphframe",
    "جرافراميس_بج_بروبيرتي_جرافرام_بروبيرتي_جراف_فرام_اربط_فيرتيسيس": "graphframes.pg.property_graphframe.PropertyGraphFrame.join_vertices",
    "جرافراميس_بج_بروبيرتي_جرافرام_بروبيرتي_جراف_فرام_بروجيكتيون_حسب": "graphframes.pg.property_graphframe.PropertyGraphFrame.projection_by",
    "جرافراميس_بج_بروبيرتي_جراوبس_بروبيرتي_جمّع": "graphframes.pg.property_groups.PropertyGroup",
    "جرافراميس_بج_بروبيرتي_جراوبس_بروبيرتي_جمّع_جلب_بيانات": "graphframes.pg.property_groups.PropertyGroup.get_data",
    "جرافراميس_بج_بروبيرتي_جراوبس_فيرتيكس_بروبيرتي_جمّع": "graphframes.pg.property_groups.VertexPropertyGroup",
    "جرافراميس_بج_بروبيرتي_جراوبس_يدج_بروبيرتي_جمّع": "graphframes.pg.property_groups.EdgePropertyGroup",
    "جرافراميس_بج_بروبيرتي_جراوبس_ينفاليد_بروبيرتي_جمّع_استثناء": "graphframes.pg.property_groups.InvalidPropertyGroupException",
    "جرافراميس_جرافرام_اجريجات_نيغبورس": "graphframes.graphframe.AggregateNeighbors",
    "جرافراميس_جرافرام_اجريجات_نيغبورس_دست_اتر": "graphframes.graphframe.AggregateNeighbors.dst_attr",
    "جرافراميس_جرافرام_اجريجات_نيغبورس_سرك_اتر": "graphframes.graphframe.AggregateNeighbors.src_attr",
    "جرافراميس_جرافرام_اجريجات_نيغبورس_يدج_اتر": "graphframes.graphframe.AggregateNeighbors.edge_attr",
    "جرافراميس_جرافرام_جراف_فرام": "graphframes.graphframe.GraphFrame",
    "جرافراميس_جرافرام_جراف_فرام_أسقط_يسولاتيد_فيرتيسيس": "graphframes.graphframe.GraphFrame.dropIsolatedVertices",
    "جرافراميس_جرافرام_جراف_فرام_اجريجات_ميساجيس": "graphframes.graphframe.GraphFrame.aggregateMessages",
    "جرافراميس_جرافرام_جراف_فرام_اجريجات_نيغبورس": "graphframes.graphframe.GraphFrame.aggregate_neighbors",
    "جرافراميس_جرافرام_جراف_فرام_اس_معكوس": "graphframes.graphframe.GraphFrame.as_reversed",
    "جرافراميس_جرافرام_جراف_فرام_اس_ونديريكتيد": "graphframes.graphframe.GraphFrame.as_undirected",
    "جرافراميس_جرافرام_جراف_فرام_الأقصر_باثس": "graphframes.graphframe.GraphFrame.shortestPaths",
    "جرافراميس_جرافرام_جراف_فرام_باج_رانك": "graphframes.graphframe.GraphFrame.pageRank",
    "جرافراميس_جرافرام_جراف_فرام_باراليل_بيرسوناليزيد_باج_رانك": "graphframes.graphframe.GraphFrame.parallelPersonalizedPageRank",
    "جرافراميس_جرافرام_جراف_فرام_بفس": "graphframes.graphframe.GraphFrame.bfs",
    "جرافراميس_جرافرام_جراف_فرام_بوير_يتيراتيون_كلوستيرينج": "graphframes.graphframe.GraphFrame.powerIterationClustering",
    "جرافراميس_جرافرام_جراف_فرام_بيرسيست": "graphframes.graphframe.GraphFrame.persist",
    "جرافراميس_جرافرام_جراف_فرام_تريانجل_عدد": "graphframes.graphframe.GraphFrame.triangleCount",
    "جرافراميس_جرافرام_جراف_فرام_جد": "graphframes.graphframe.GraphFrame.find",
    "جرافراميس_جرافرام_جراف_فرام_ديتيكتينج_سيكليس": "graphframes.graphframe.GraphFrame.detectingCycles",
    "جرافراميس_جرافرام_جراف_فرام_ذاكرة_مؤقتة": "graphframes.graphframe.GraphFrame.cache",
    "جرافراميس_جرافرام_جراف_فرام_سترونجلي_كونيكتيد_كومبونينتس": "graphframes.graphframe.GraphFrame.stronglyConnectedComponents",
    "جرافراميس_جرافرام_جراف_فرام_سفد_زائد_زائد": "graphframes.graphframe.GraphFrame.svdPlusPlus",
    "جرافراميس_جرافرام_جراف_فرام_صفّي_فيرتيسيس": "graphframes.graphframe.GraphFrame.filterVertices",
    "جرافراميس_جرافرام_جراف_فرام_صفّي_يدجيس": "graphframes.graphframe.GraphFrame.filterEdges",
    "جرافراميس_جرافرام_جراف_فرام_فاليدات": "graphframes.graphframe.GraphFrame.validate",
    "جرافراميس_جرافرام_جراف_فرام_ك_كور": "graphframes.graphframe.GraphFrame.k_core",
    "جرافراميس_جرافرام_جراف_فرام_كل_باثس": "graphframes.graphframe.GraphFrame.all_paths",
    "جرافراميس_جرافرام_جراف_فرام_كونيكتيد_كومبونينتس": "graphframes.graphframe.GraphFrame.connectedComponents",
    "جرافراميس_جرافرام_جراف_فرام_لابيل_بروباجاتيون": "graphframes.graphframe.GraphFrame.labelPropagation",
    "جرافراميس_جرافرام_جراف_فرام_ماكسيمال_ينديبيندينت_ضبط": "graphframes.graphframe.GraphFrame.maximal_independent_set",
    "جرافراميس_جرافرام_جراف_فرام_نوع_اوت_ديجري": "graphframes.graphframe.GraphFrame.type_out_degree",
    "جرافراميس_جرافرام_جراف_فرام_نوع_ديجري": "graphframes.graphframe.GraphFrame.type_degree",
    "جرافراميس_جرافرام_جراف_فرام_نوع_ين_ديجري": "graphframes.graphframe.GraphFrame.type_in_degree",
    "جرافراميس_جرافرام_جراف_فرام_نيغبورهود_اوار_كدلب": "graphframes.graphframe.GraphFrame.neighborhood_aware_cdlp",
    "جرافراميس_جرافرام_جراف_فرام_هيبير_انف": "graphframes.graphframe.GraphFrame.hyper_anf",
    "جرافراميس_جرافرام_جراف_فرام_ونبيرسيست": "graphframes.graphframe.GraphFrame.unpersist",
    "جرافراميس_جرافرام_عشوائي_والك_يمبيدينجس": "graphframes.graphframe.RandomWalkEmbeddings",
    "جرافراميس_جرافرام_عشوائي_والك_يمبيدينجس_شغّل": "graphframes.graphframe.RandomWalkEmbeddings.run",
    "جرافراميس_جرافرام_عشوائي_والك_يمبيدينجس_ضبط_رو_موديل": "graphframes.graphframe.RandomWalkEmbeddings.set_rw_model",
    "جرافراميس_جرافرام_عشوائي_والك_يمبيدينجس_ضبط_كلمة_2_فيك": "graphframes.graphframe.RandomWalkEmbeddings.set_word2vec",
    "جرافراميس_جرافرام_عشوائي_والك_يمبيدينجس_ضبط_كلين_وب_بعد_شغّل": "graphframes.graphframe.RandomWalkEmbeddings.set_clean_up_after_run",
    "جرافراميس_جرافرام_عشوائي_والك_يمبيدينجس_ضبط_نيغبورس_اجريجاتيون": "graphframes.graphframe.RandomWalkEmbeddings.set_neighbors_aggregation",
    "جرافراميس_جرافرام_عشوائي_والك_يمبيدينجس_ضبط_هاش_2_فيك": "graphframes.graphframe.RandomWalkEmbeddings.set_hash2vec",
    "جرافراميس_جرافرام_عشوائي_والك_يمبيدينجس_وس_مخزّن_عشوائي_والكس": "graphframes.graphframe.RandomWalkEmbeddings.use_cached_random_walks",
    "جرافراميس_جرافرام_عشوائي_والك_يمبيدينجس_ونسيت_نيغبورس_اجريجاتيون": "graphframes.graphframe.RandomWalkEmbeddings.unset_neighbors_aggregation",
    "جرافراميس_كونسول_مين": "graphframes.console.main",
    "جرافراميس_ليب_اجريجات_ميساجيس_اجريجات_ميساجيس": "graphframes.lib.aggregate_messages.AggregateMessages",
    "جرافراميس_ليب_بريجيل_بريجيل": "graphframes.lib.pregel.Pregel",
    "جرافراميس_ليب_بريجيل_بريجيل_اج_مسجس": "graphframes.lib.pregel.Pregel.aggMsgs",
    "جرافراميس_ليب_بريجيل_بريجيل_دست": "graphframes.lib.pregel.Pregel.dst",
    "جرافراميس_ليب_بريجيل_بريجيل_ريكويريد_دست_كولومنس": "graphframes.lib.pregel.Pregel.required_dst_columns",
    "جرافراميس_ليب_بريجيل_بريجيل_ريكويريد_سرك_كولومنس": "graphframes.lib.pregel.Pregel.required_src_columns",
    "جرافراميس_ليب_بريجيل_بريجيل_ريكويريد_يدج_كولومنس": "graphframes.lib.pregel.Pregel.required_edge_columns",
    "جرافراميس_ليب_بريجيل_بريجيل_سرك": "graphframes.lib.pregel.Pregel.src",
    "جرافراميس_ليب_بريجيل_بريجيل_سيند_مسج_إلى_دست": "graphframes.lib.pregel.Pregel.sendMsgToDst",
    "جرافراميس_ليب_بريجيل_بريجيل_سيند_مسج_إلى_سرك": "graphframes.lib.pregel.Pregel.sendMsgToSrc",
    "جرافراميس_ليب_بريجيل_بريجيل_شغّل": "graphframes.lib.pregel.Pregel.run",
    "جرافراميس_ليب_بريجيل_بريجيل_ضبط_أقصى_تكرار": "graphframes.lib.pregel.Pregel.setMaxIter",
    "جرافراميس_ليب_بريجيل_بريجيل_ضبط_إيقاف_يف_كل_نون_اكتيف_فيرتيسيس": "graphframes.lib.pregel.Pregel.setStopIfAllNonActiveVertices",
    "جرافراميس_ليب_بريجيل_بريجيل_ضبط_تشيكبوينت_ينتيرفال": "graphframes.lib.pregel.Pregel.setCheckpointInterval",
    "جرافراميس_ليب_بريجيل_بريجيل_ضبط_حدّث_اكتيف_فيرتيكس_يكسبريسيون": "graphframes.lib.pregel.Pregel.setUpdateActiveVertexExpression",
    "جرافراميس_ليب_بريجيل_بريجيل_ضبط_سكيب_ميساجيس_فروم_نون_اكتيف_فيرتيسيس": "graphframes.lib.pregel.Pregel.setSkipMessagesFromNonActiveVertices",
    "جرافراميس_ليب_بريجيل_بريجيل_ضبط_وس_لوكال_تشيكبوينتس": "graphframes.lib.pregel.Pregel.setUseLocalCheckpoints",
    "جرافراميس_ليب_بريجيل_بريجيل_ضبط_يرلي_ستوبينج": "graphframes.lib.pregel.Pregel.setEarlyStopping",
    "جرافراميس_ليب_بريجيل_بريجيل_ضبط_ينتيرميديات_ستوراج_ليفيل": "graphframes.lib.pregel.Pregel.setIntermediateStorageLevel",
    "جرافراميس_ليب_بريجيل_بريجيل_ضبط_ينيتيال_اكتيف_فيرتيكس_يكسبريسيون": "graphframes.lib.pregel.Pregel.setInitialActiveVertexExpression",
    "جرافراميس_ليب_بريجيل_بريجيل_مسج": "graphframes.lib.pregel.Pregel.msg",
    "جرافراميس_ليب_بريجيل_بريجيل_ويث_فيرتيكس_كولومن": "graphframes.lib.pregel.Pregel.withVertexColumn",
    "جرافراميس_ليب_بريجيل_بريجيل_يدج": "graphframes.lib.pregel.Pregel.edge",
    "جرافراميس_يكسامبليس_بيليف_بروباجاتيون_بيليف_بروباجاتيون": "graphframes.examples.belief_propagation.BeliefPropagation",
    "جرافراميس_يكسامبليس_بيليف_بروباجاتيون_بيليف_بروباجاتيون_شغّل_B_بويث_جراف_فراميس": "graphframes.examples.belief_propagation.BeliefPropagation.runBPwithGraphFrames",
    "جرافراميس_يكسامبليس_بيليف_بروباجاتيون_مين": "graphframes.examples.belief_propagation.main",
    "جرافراميس_يكسامبليس_جرافس_جرافس": "graphframes.examples.graphs.Graphs",
    "جرافراميس_يكسامبليس_جرافس_جرافس_جريد_يسينج_موديل": "graphframes.examples.graphs.Graphs.gridIsingModel",
    "جرافراميس_يكسامبليس_جرافس_جرافس_فريندس": "graphframes.examples.graphs.Graphs.friends",
}

GRAPHFRAMES_PY_CONSTS = {
    "جرافراميس_بج_بروبيرتي_جرافرام_TYPE_تشيكينج": "graphframes.pg.property_graphframe.TYPE_CHECKING",
    "جرافراميس_بج_بروبيرتي_جرافرام_بروبيرتي_جراف_فرام_بروبيرتي_GROUP_COL_NAME": "graphframes.pg.property_graphframe.PropertyGraphFrame.PROPERTY_GROUP_COL_NAME",
    "جرافراميس_بج_بروبيرتي_جرافرام_بروبيرتي_جراف_فرام_يكستيرنال_ID": "graphframes.pg.property_graphframe.PropertyGraphFrame.EXTERNAL_ID",
    "جرافراميس_بج_بروبيرتي_جراوبس_TYPE_تشيكينج": "graphframes.pg.property_groups.TYPE_CHECKING",
    "جرافراميس_جرافرام_DST": "graphframes.graphframe.DST",
    "جرافراميس_جرافرام_EDGE": "graphframes.graphframe.EDGE",
    "جرافراميس_جرافرام_ID": "graphframes.graphframe.ID",
    "جرافراميس_جرافرام_SRC": "graphframes.graphframe.SRC",
    "جرافراميس_جرافرام_TYPE_تشيكينج": "graphframes.graphframe.TYPE_CHECKING",
    "جرافراميس_جرافرام_جراف_فرام_DST": "graphframes.graphframe.GraphFrame.DST",
    "جرافراميس_جرافرام_جراف_فرام_EDGE": "graphframes.graphframe.GraphFrame.EDGE",
    "جرافراميس_جرافرام_جراف_فرام_ID": "graphframes.graphframe.GraphFrame.ID",
    "جرافراميس_جرافرام_جراف_فرام_SRC": "graphframes.graphframe.GraphFrame.SRC",
    "جرافراميس_جرافرام_جراف_فرام_ويغت": "graphframes.graphframe.GraphFrame.WEIGHT",
    "جرافراميس_جرافرام_ويغت": "graphframes.graphframe.WEIGHT",
    "جرافراميس_كونسول_ميسينج_توتوريالس_EXTRA_MSG": "graphframes.console.MISSING_TUTORIALS_EXTRA_MSG",
}

IMPORT_MODULES = ['graphframes', 'graphframes.console', 'graphframes.examples.belief_propagation', 'graphframes.examples.graphs', 'graphframes.graphframe', 'graphframes.lib.aggregate_messages', 'graphframes.lib.pregel', 'graphframes.pg.property_graphframe', 'graphframes.pg.property_groups']
IMPORT_CHECK = r"(?<![\w.])(?:graphframes)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GRAPHFRAMES_PY_HELP = [
    "# graphframes_py - مكتبة graphframes للغة APL",
]

_GRAPHFRAMES_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _graphframes_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GRAPHFRAMES_PY_CONSTS:
        return GRAPHFRAMES_PY_CONSTS[word]
    if word in GRAPHFRAMES_PY_FUNCS:
        return GRAPHFRAMES_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GRAPHFRAMES_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GRAPHFRAMES_PY_TOKEN.sub(_graphframes_py_replace, text)

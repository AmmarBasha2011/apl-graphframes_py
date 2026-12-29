Last updated: 2026-12-04

# مكتبة graphframes_py للغة APL

مكتبة graphframes للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `graphframes`.

## التثبيت

```
عمار مكتبة تحميل graphframes_py
```

أو من داخل مشروعك:

```apl
استورد graphframes
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `graphframes`، فلازم تكون متسطبة:

```
pip install graphframes-py
```

## الكلمات اللي بتضيفها

**100 عنصراً عربياً** (الدوال: 84، الثوابت: 16).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `جرافراميس_بج_بروبيرتي_جرافرام_بروبيرتي_جراف_فرام` | `graphframes.pg.property_graphframe.PropertyGraphFrame` | دالة |
| `جرافراميس_بج_بروبيرتي_جرافرام_بروبيرتي_جراف_فرام_إلى_جرافرام` | `graphframes.pg.property_graphframe.PropertyGraphFrame.to_graphframe` | دالة |
| `جرافراميس_بج_بروبيرتي_جرافرام_بروبيرتي_جراف_فرام_اربط_فيرتيسيس` | `graphframes.pg.property_graphframe.PropertyGraphFrame.join_vertices` | دالة |
| `جرافراميس_بج_بروبيرتي_جرافرام_بروبيرتي_جراف_فرام_بروجيكتيون_حسب` | `graphframes.pg.property_graphframe.PropertyGraphFrame.projection_by` | دالة |
| `جرافراميس_بج_بروبيرتي_جراوبس_بروبيرتي_جمّع` | `graphframes.pg.property_groups.PropertyGroup` | دالة |
| `جرافراميس_بج_بروبيرتي_جراوبس_بروبيرتي_جمّع_جلب_بيانات` | `graphframes.pg.property_groups.PropertyGroup.get_data` | دالة |
| `جرافراميس_بج_بروبيرتي_جراوبس_فيرتيكس_بروبيرتي_جمّع` | `graphframes.pg.property_groups.VertexPropertyGroup` | دالة |
| `جرافراميس_بج_بروبيرتي_جراوبس_يدج_بروبيرتي_جمّع` | `graphframes.pg.property_groups.EdgePropertyGroup` | دالة |
| `جرافراميس_بج_بروبيرتي_جراوبس_ينفاليد_بروبيرتي_جمّع_استثناء` | `graphframes.pg.property_groups.InvalidPropertyGroupException` | دالة |
| `جرافراميس_جرافرام_اجريجات_نيغبورس` | `graphframes.graphframe.AggregateNeighbors` | دالة |
| `جرافراميس_جرافرام_اجريجات_نيغبورس_دست_اتر` | `graphframes.graphframe.AggregateNeighbors.dst_attr` | دالة |
| `جرافراميس_جرافرام_اجريجات_نيغبورس_سرك_اتر` | `graphframes.graphframe.AggregateNeighbors.src_attr` | دالة |
| `جرافراميس_جرافرام_اجريجات_نيغبورس_يدج_اتر` | `graphframes.graphframe.AggregateNeighbors.edge_attr` | دالة |
| `جرافراميس_جرافرام_جراف_فرام` | `graphframes.graphframe.GraphFrame` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_أسقط_يسولاتيد_فيرتيسيس` | `graphframes.graphframe.GraphFrame.dropIsolatedVertices` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_اجريجات_ميساجيس` | `graphframes.graphframe.GraphFrame.aggregateMessages` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_اجريجات_نيغبورس` | `graphframes.graphframe.GraphFrame.aggregate_neighbors` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_اس_معكوس` | `graphframes.graphframe.GraphFrame.as_reversed` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_اس_ونديريكتيد` | `graphframes.graphframe.GraphFrame.as_undirected` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_الأقصر_باثس` | `graphframes.graphframe.GraphFrame.shortestPaths` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_باج_رانك` | `graphframes.graphframe.GraphFrame.pageRank` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_باراليل_بيرسوناليزيد_باج_رانك` | `graphframes.graphframe.GraphFrame.parallelPersonalizedPageRank` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_بفس` | `graphframes.graphframe.GraphFrame.bfs` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_بوير_يتيراتيون_كلوستيرينج` | `graphframes.graphframe.GraphFrame.powerIterationClustering` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_بيرسيست` | `graphframes.graphframe.GraphFrame.persist` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_تريانجل_عدد` | `graphframes.graphframe.GraphFrame.triangleCount` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_جد` | `graphframes.graphframe.GraphFrame.find` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_ديتيكتينج_سيكليس` | `graphframes.graphframe.GraphFrame.detectingCycles` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_ذاكرة_مؤقتة` | `graphframes.graphframe.GraphFrame.cache` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_سترونجلي_كونيكتيد_كومبونينتس` | `graphframes.graphframe.GraphFrame.stronglyConnectedComponents` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_سفد_زائد_زائد` | `graphframes.graphframe.GraphFrame.svdPlusPlus` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_صفّي_فيرتيسيس` | `graphframes.graphframe.GraphFrame.filterVertices` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_صفّي_يدجيس` | `graphframes.graphframe.GraphFrame.filterEdges` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_فاليدات` | `graphframes.graphframe.GraphFrame.validate` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_ك_كور` | `graphframes.graphframe.GraphFrame.k_core` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_كل_باثس` | `graphframes.graphframe.GraphFrame.all_paths` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_كونيكتيد_كومبونينتس` | `graphframes.graphframe.GraphFrame.connectedComponents` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_لابيل_بروباجاتيون` | `graphframes.graphframe.GraphFrame.labelPropagation` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_ماكسيمال_ينديبيندينت_ضبط` | `graphframes.graphframe.GraphFrame.maximal_independent_set` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_نوع_اوت_ديجري` | `graphframes.graphframe.GraphFrame.type_out_degree` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_نوع_ديجري` | `graphframes.graphframe.GraphFrame.type_degree` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_نوع_ين_ديجري` | `graphframes.graphframe.GraphFrame.type_in_degree` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_نيغبورهود_اوار_كدلب` | `graphframes.graphframe.GraphFrame.neighborhood_aware_cdlp` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_هيبير_انف` | `graphframes.graphframe.GraphFrame.hyper_anf` | دالة |
| `جرافراميس_جرافرام_جراف_فرام_ونبيرسيست` | `graphframes.graphframe.GraphFrame.unpersist` | دالة |
| `جرافراميس_جرافرام_عشوائي_والك_يمبيدينجس` | `graphframes.graphframe.RandomWalkEmbeddings` | دالة |
| `جرافراميس_جرافرام_عشوائي_والك_يمبيدينجس_شغّل` | `graphframes.graphframe.RandomWalkEmbeddings.run` | دالة |
| `جرافراميس_جرافرام_عشوائي_والك_يمبيدينجس_ضبط_رو_موديل` | `graphframes.graphframe.RandomWalkEmbeddings.set_rw_model` | دالة |
| `جرافراميس_جرافرام_عشوائي_والك_يمبيدينجس_ضبط_كلمة_2_فيك` | `graphframes.graphframe.RandomWalkEmbeddings.set_word2vec` | دالة |
| `جرافراميس_جرافرام_عشوائي_والك_يمبيدينجس_ضبط_كلين_وب_بعد_شغّل` | `graphframes.graphframe.RandomWalkEmbeddings.set_clean_up_after_run` | دالة |
| `جرافراميس_جرافرام_عشوائي_والك_يمبيدينجس_ضبط_نيغبورس_اجريجاتيون` | `graphframes.graphframe.RandomWalkEmbeddings.set_neighbors_aggregation` | دالة |
| `جرافراميس_جرافرام_عشوائي_والك_يمبيدينجس_ضبط_هاش_2_فيك` | `graphframes.graphframe.RandomWalkEmbeddings.set_hash2vec` | دالة |
| `جرافراميس_جرافرام_عشوائي_والك_يمبيدينجس_وس_مخزّن_عشوائي_والكس` | `graphframes.graphframe.RandomWalkEmbeddings.use_cached_random_walks` | دالة |
| `جرافراميس_جرافرام_عشوائي_والك_يمبيدينجس_ونسيت_نيغبورس_اجريجاتيون` | `graphframes.graphframe.RandomWalkEmbeddings.unset_neighbors_aggregation` | دالة |
| `جرافراميس_كونسول_مين` | `graphframes.console.main` | دالة |
| `جرافراميس_ليب_اجريجات_ميساجيس_اجريجات_ميساجيس` | `graphframes.lib.aggregate_messages.AggregateMessages` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل` | `graphframes.lib.pregel.Pregel` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_اج_مسجس` | `graphframes.lib.pregel.Pregel.aggMsgs` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_دست` | `graphframes.lib.pregel.Pregel.dst` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_ريكويريد_دست_كولومنس` | `graphframes.lib.pregel.Pregel.required_dst_columns` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_ريكويريد_سرك_كولومنس` | `graphframes.lib.pregel.Pregel.required_src_columns` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_ريكويريد_يدج_كولومنس` | `graphframes.lib.pregel.Pregel.required_edge_columns` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_سرك` | `graphframes.lib.pregel.Pregel.src` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_سيند_مسج_إلى_دست` | `graphframes.lib.pregel.Pregel.sendMsgToDst` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_سيند_مسج_إلى_سرك` | `graphframes.lib.pregel.Pregel.sendMsgToSrc` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_شغّل` | `graphframes.lib.pregel.Pregel.run` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_ضبط_أقصى_تكرار` | `graphframes.lib.pregel.Pregel.setMaxIter` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_ضبط_إيقاف_يف_كل_نون_اكتيف_فيرتيسيس` | `graphframes.lib.pregel.Pregel.setStopIfAllNonActiveVertices` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_ضبط_تشيكبوينت_ينتيرفال` | `graphframes.lib.pregel.Pregel.setCheckpointInterval` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_ضبط_حدّث_اكتيف_فيرتيكس_يكسبريسيون` | `graphframes.lib.pregel.Pregel.setUpdateActiveVertexExpression` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_ضبط_سكيب_ميساجيس_فروم_نون_اكتيف_فيرتيسيس` | `graphframes.lib.pregel.Pregel.setSkipMessagesFromNonActiveVertices` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_ضبط_وس_لوكال_تشيكبوينتس` | `graphframes.lib.pregel.Pregel.setUseLocalCheckpoints` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_ضبط_يرلي_ستوبينج` | `graphframes.lib.pregel.Pregel.setEarlyStopping` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_ضبط_ينتيرميديات_ستوراج_ليفيل` | `graphframes.lib.pregel.Pregel.setIntermediateStorageLevel` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_ضبط_ينيتيال_اكتيف_فيرتيكس_يكسبريسيون` | `graphframes.lib.pregel.Pregel.setInitialActiveVertexExpression` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_مسج` | `graphframes.lib.pregel.Pregel.msg` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_ويث_فيرتيكس_كولومن` | `graphframes.lib.pregel.Pregel.withVertexColumn` | دالة |
| `جرافراميس_ليب_بريجيل_بريجيل_يدج` | `graphframes.lib.pregel.Pregel.edge` | دالة |
| `جرافراميس_يكسامبليس_بيليف_بروباجاتيون_بيليف_بروباجاتيون` | `graphframes.examples.belief_propagation.BeliefPropagation` | دالة |
| `جرافراميس_يكسامبليس_بيليف_بروباجاتيون_بيليف_بروباجاتيون_شغّل_B_بويث_جراف_فراميس` | `graphframes.examples.belief_propagation.BeliefPropagation.runBPwithGraphFrames` | دالة |
| `جرافراميس_يكسامبليس_بيليف_بروباجاتيون_مين` | `graphframes.examples.belief_propagation.main` | دالة |
| `جرافراميس_يكسامبليس_جرافس_جرافس` | `graphframes.examples.graphs.Graphs` | دالة |
| `جرافراميس_يكسامبليس_جرافس_جرافس_جريد_يسينج_موديل` | `graphframes.examples.graphs.Graphs.gridIsingModel` | دالة |
| `جرافراميس_يكسامبليس_جرافس_جرافس_فريندس` | `graphframes.examples.graphs.Graphs.friends` | دالة |
| `جرافراميس_بج_بروبيرتي_جرافرام_TYPE_تشيكينج` | `graphframes.pg.property_graphframe.TYPE_CHECKING` | ثابت |
| `جرافراميس_بج_بروبيرتي_جرافرام_بروبيرتي_جراف_فرام_بروبيرتي_GROUP_COL_NAME` | `graphframes.pg.property_graphframe.PropertyGraphFrame.PROPERTY_GROUP_COL_NAME` | ثابت |
| `جرافراميس_بج_بروبيرتي_جرافرام_بروبيرتي_جراف_فرام_يكستيرنال_ID` | `graphframes.pg.property_graphframe.PropertyGraphFrame.EXTERNAL_ID` | ثابت |
| `جرافراميس_بج_بروبيرتي_جراوبس_TYPE_تشيكينج` | `graphframes.pg.property_groups.TYPE_CHECKING` | ثابت |
| `جرافراميس_جرافرام_DST` | `graphframes.graphframe.DST` | ثابت |
| `جرافراميس_جرافرام_EDGE` | `graphframes.graphframe.EDGE` | ثابت |
| `جرافراميس_جرافرام_ID` | `graphframes.graphframe.ID` | ثابت |
| `جرافراميس_جرافرام_SRC` | `graphframes.graphframe.SRC` | ثابت |
| `جرافراميس_جرافرام_TYPE_تشيكينج` | `graphframes.graphframe.TYPE_CHECKING` | ثابت |
| `جرافراميس_جرافرام_جراف_فرام_DST` | `graphframes.graphframe.GraphFrame.DST` | ثابت |
| `جرافراميس_جرافرام_جراف_فرام_EDGE` | `graphframes.graphframe.GraphFrame.EDGE` | ثابت |
| `جرافراميس_جرافرام_جراف_فرام_ID` | `graphframes.graphframe.GraphFrame.ID` | ثابت |
| `جرافراميس_جرافرام_جراف_فرام_SRC` | `graphframes.graphframe.GraphFrame.SRC` | ثابت |
| `جرافراميس_جرافرام_جراف_فرام_ويغت` | `graphframes.graphframe.GraphFrame.WEIGHT` | ثابت |
| `جرافراميس_جرافرام_ويغت` | `graphframes.graphframe.WEIGHT` | ثابت |
| `جرافراميس_كونسول_ميسينج_توتوريالس_EXTRA_MSG` | `graphframes.console.MISSING_TUTORIALS_EXTRA_MSG` | ثابت |

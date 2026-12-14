|     |     |     |     |     | Searching | for | MobileNetV3 |     |     |     |     |     |
| --- | --- | --- | --- | --- | --------- | --- | ----------- | --- | --- | --- | --- | --- |
AndrewHoward1 MarkSandler1 GraceChu1 Liang-ChiehChen1 BoChen1 MingxingTan2
WeijunWang1 YukunZhu1 RuomingPang2 VijayVasudevan2 QuocV.Le2 HartwigAdam1
1GoogleAI,2GoogleBrain
{howarda,sandler,cxy,lcchen,bochen,tanmingxing,weijunw,yukun,rpang,vrv,qvl,hadam}@google.com
9102 voN 02  ]VC.sc[  5v44220.5091:viXra
Abstract Small mobile models, 20-40ms CPU latency Large mobile models, 40-100ms CPU latency
|     |     |     |     |     |     |     | 72      |      |     | 78  |      |           |
| --- | --- | --- | --- | --- | --- | --- | ------- | ---- | --- | --- | ---- | --------- |
|     |     |     |     |     |     |     |         | 70.4 |     |     |      | 76.6 76.7 |
|     |     |     |     |     |     |     | 70      |      |     | 76  |      | 75.275.6  |
|     |     |     |     |     |     |     | 68 67.5 |      |     |     | 75.2 | 74.6      |
We present the next generation of MobileNets based on % ,1 poT ,ycaruccA 66 65.4 66.0 65.4 % ,1 poT ,ycaruccA 74
64.9
| acombinationofcomplementarysearchtechniquesaswell |     |     |     |     |     |     | 64  |     |     | 72  |     | 71.9 |
| ------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- |
as a novel architecture design. MobileNetV3 is tuned to 62 70 70.0 MobileNetV3 large
60 60.3
|     |     |     |     |     |     |     |     | MobileNetV3 small |     |     |     | ProxylessNAS |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------------- | --- | --- | --- | ------------ |
mobile phone CPUs through a combination of hardware- 58 MnasNet-small 68 MnasNet-A
awarenetworkarchitecturesearch(NAS)complementedby 56 MobileNetV2 66 MobileNetV2
|     |     |     |     |     |     |     | 54 15 | 2 0 | 2 5 30 | 35 40 | 50  | 60 70 80 90 100 110 |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | ------ | ----- | --- | ------------------- |
the NetAdapt algorithm and then subsequently improved L a tency, pixe l  1, ms Latency, pixel 1, ms
throughnovelarchitectureadvances. Thispaperstartsthe Figure 1. The trade-off between Pixel 1 latency and top-1 Ima-
exploration of how automated search algorithms and net- geNetaccuracy.Allmodelsusetheinputresolution224.V3large
|             |     |               |     |            |               |     | and V3 small | use | multipliers | 0.75, | 1 and | 1.25 to show optimal |
| ----------- | --- | ------------- | --- | ---------- | ------------- | --- | ------------ | --- | ----------- | ----- | ----- | -------------------- |
| work design | can | work together |     | to harness | complementary |     |              |     |             |       |       |                      |
frontier. Alllatenciesweremeasuredonasinglelargecoreofthe
| approachesimprovingtheoverallstateoftheart. |           |     |     |           |        | Through |                           |     |     |                              |     |     |
| ------------------------------------------- | --------- | --- | --- | --------- | ------ | ------- | ------------------------- | --- | --- | ---------------------------- | --- | --- |
|                                             |           |     |     |           |        |         | samedeviceusingTFLite[1]. |     |     | MobileNetV3-SmallandLargeare |     |     |
| this process                                | we create | two | new | MobileNet | models | for re- |                           |     |     |                              |     |     |
ourproposednext-generationmobilemodels.
| lease: MobileNetV3-Large |          |     | and | MobileNetV3-Small |            | which |     |     |     |     |     |     |
| ------------------------ | -------- | --- | --- | ----------------- | ---------- | ----- | --- | --- | --- | --- | --- | --- |
| are targeted             | for high | and | low | resource          | use cases. | These |     |     |     |     |     |     |
Accuracy vs MAdds vs model size
| models         | are then | adapted  | and           | applied | to the | tasks of ob- |     |     |     |     |     |     |
| -------------- | -------- | -------- | ------------- | ------- | ------ | ------------ | --- | --- | --- | --- | --- | --- |
| ject detection | and      | semantic | segmentation. |         | For    | the task of  |     |     |     |     |     |     |
80
| semantic | segmentation | (or | any | dense pixel | prediction), | we  |     |     |     |     |     |     |
| -------- | ------------ | --- | --- | ----------- | ------------ | --- | --- | --- | --- | --- | --- | --- |
1poT ,tenegamI ,ycaruccA
| proposeanewefficientsegmentationdecoderLiteReduced |     |     |     |     |     |     | 70  |     |     |     |     |     |
| -------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Atrous Spatial Pyramid Pooling (LR-ASPP). We achieve InceptionV2
MnasNet-A
MnasNet-small
| newstateoftheartresultsformobileclassification,detec- |     |     |     |     |     |     | 60  |     |     |     |     |     |
| ----------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
MobileNetV2
tion and segmentation. MobileNetV3-Large is 3.2% more MobileNetV3
| accurateonImageNetclassificationwhilereducinglatency |     |     |     |     |     |     |     |     |     |     |     | NasNet       |
| ---------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------------ |
|                                                      |     |     |     |     |     |     | 50  |     |     |     |     | ProxylessNAS |
by 20% compared to MobileNetV2. MobileNetV3-Small is ResNet-50
ShuffleNetV2
| 6.6% more | accurate | compared |     | to a MobileNetV2 |     | model | 40  |     |     |     |     |           |
| --------- | -------- | -------- | --- | ---------------- | --- | ----- | --- | --- | --- | --- | --- | --------- |
|           |          |          |     |                  |     |       | 10  | 30  | 100 | 300 |     | 1000 3000 |
Multiply Add, Millions
| with comparable |     | latency. | MobileNetV3-Large |     |     | detection |     |     |     |     |     |     |
| --------------- | --- | -------- | ----------------- | --- | --- | --------- | --- | --- | --- | --- | --- | --- |
Figure2.Thetrade-offbetweenMAddsandtop-1accuracy. This
| is over | 25% faster | at roughly |     | the same | accuracy | as Mo- |     |     |     |     |     |     |
| ------- | ---------- | ---------- | --- | -------- | -------- | ------ | --- | --- | --- | --- | --- | --- |
allowstocomparemodelsthatweretargeteddifferenthardwareor
| bileNetV2 | on COCO    | detection. |             | MobileNetV3-Large |        | LR-        |                                             |             |     |             |     |                      |
| --------- | ---------- | ---------- | ----------- | ----------------- | ------ | ---------- | ------------------------------------------- | ----------- | --- | ----------- | --- | -------------------- |
|           |            |            |             |                   |        |            | software                                    | frameworks. | All | MobileNetV3 | are | for input resolution |
| ASPP is   | 34% faster | than       | MobileNetV2 |                   | R-ASPP | at similar |                                             |             |     |             |     |                      |
|           |            |            |             |                   |        |            | 224andusemultipliers0.35,0.5,0.75,1and1.25. |             |     |             |     | Seesection6          |
accuracyforCityscapessegmentation.
forotherresolutions.Bestviewedincolor.
helppreservebatterylifethroughreducedpowerconsump-
1.Introduction
tion.
Efficient neural networks are becoming ubiquitous in This paper describes the approach we took to develop
mobile applications enabling entirely new on-device expe- MobileNetV3 Large and Small models in order to deliver
riences. Theyarealsoakeyenablerofpersonalprivacyal- the next generation of high accuracy efficient neural net-
lowingausertogainthebenefitsofneuralnetworkswithout workmodelstopoweron-devicecomputervision. Thenew
needingtosendtheirdatatotheservertobeevaluated. Ad- networkspushthestateoftheartforwardanddemonstrate
vances in neural network efficiency not only improve user howtoblendautomatedsearchwithnovelarchitecturead-
experience via higher accuracy and lower latency, but also vancestobuildeffectivemodels.

Thegoalofthispaperistodevelopthebestpossiblemo- searchframeworkisusedin[28,5,45]withgradient-based
bilecomputervisionarchitecturesoptimizingtheaccuracy- optimization. Focusing on adapting existing networks to
latencytradeoffonmobiledevices. Toaccomplishthiswe constrained mobile platforms, [48, 15, 12] proposed more
introduce(1)complementarysearchtechniques,(2)newef- efficientautomatednetworksimplificationalgorithms.
ficientversionsofnonlinearitiespracticalforthemobileset-
|              |               |     |            |         |          |             |           | Quantization |               | [23, 25, | 47,       | 41, 51,     | 52, 37] | is another  |
| ------------ | ------------- | --- | ---------- | ------- | -------- | ----------- | --------- | ------------ | ------------- | -------- | --------- | ----------- | ------- | ----------- |
| ting, (3)    | new efficient |     | network    | design, | (4)      | a new       | efficient |              |               |          |           |             |         |             |
|              |               |     |            |         |          |             |           | important    | complementary |          | effort    | to improve  |         | the network |
| segmentation | decoder.      |     | We present |         | thorough | experiments |           |              |               |          |           |             |         |             |
|              |               |     |            |         |          |             |           | efficiency   | through       | reduced  | precision | arithmetic. |         | Finally,    |
demonstratingtheefficacyandvalueofeachtechniqueeval- knowledge distillation [4, 17] offers an additional comple-
uatedonawiderangeofusecasesandmobilephones.
|           |     |           |     |          |          |      |        | mentary | method | to generate | small | accurate | ”student” | net- |
| --------- | --- | --------- | --- | -------- | -------- | ---- | ------ | ------- | ------ | ----------- | ----- | -------- | --------- | ---- |
| The paper | is  | organized | as  | follows. | We start | with | a dis- |         |        |             |       |          |           |      |
workswiththeguidanceofalarge”teacher”network.
| cussionofrelatedworkinSection2.             |     |     |     |     | Section3reviewsthe |          |     |     |     |     |     |     |     |     |
| ------------------------------------------- | --- | --- | --- | --- | ------------------ | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
| efficientbuildingblocksusedformobilemodels. |     |     |     |     |                    | Section4 |     |     |     |     |     |     |     |     |
reviews architecture search and the complementary nature 3.EfficientMobileBuildingBlocks
| ofMnasNetandNetAdaptalgorithms. |     |     |     |     | Section5describes |     |     |     |     |     |     |     |     |     |
| ------------------------------- | --- | --- | --- | --- | ----------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
novelarchitecturedesignimprovingontheefficiencyofthe
Mobilemodelshavebeenbuiltonincreasinglymoreeffi-
| models | found through |     | the joint | search. | Section | 6   | presents |                      |     |                                 |     |     |     |     |
| ------ | ------------- | --- | --------- | ------- | ------- | --- | -------- | -------------------- | --- | ------------------------------- | --- | --- | --- | --- |
|        |               |     |           |         |         |     |          | cientbuildingblocks. |     | MobileNetV1[19]introduceddepth- |     |     |     |     |
extensiveexperimentsforclassification,detectionandseg-
wiseseparableconvolutionsasanefficientreplacementfor
mentationinorderdodemonstrateefficacyandunderstand
|                   |     |              |     |           |         |     |          | traditionalconvolutionlayers. |     |     |     | Depthwiseseparableconvo- |     |     |
| ----------------- | --- | ------------ | --- | --------- | ------- | --- | -------- | ----------------------------- | --- | --- | --- | ------------------------ | --- | --- |
| the contributions |     | of different |     | elements. | Section | 7   | contains |                               |     |     |     |                          |     |     |
lutionseffectivelyfactorizetraditionalconvolutionbysep-
conclusionsandfuturework.
|     |     |     |     |     |     |     |     | arating spatial |           | filtering | from the | feature      | generation | mech-      |
| --- | --- | --- | --- | --- | --- | --- | --- | --------------- | --------- | --------- | -------- | ------------ | ---------- | ---------- |
|     |     |     |     |     |     |     |     | anism.          | Depthwise | separable |          | convolutions | are        | defined by |
2.RelatedWork
|     |     |     |     |     |     |     |     | twoseparatelayers: |     | lightweightdepthwiseconvolutionfor |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------------ | --- | ---------------------------------- | --- | --- | --- | --- |
Designing deep neural network architecture for the op- spatialfilteringandheavier1x1pointwiseconvolutionsfor
| timal trade-off |     | between | accuracy | and | efficiency | has | been | featuregeneration. |     |     |     |     |     |     |
| --------------- | --- | ------- | -------- | --- | ---------- | --- | ---- | ------------------ | --- | --- | --- | --- | --- | --- |
an active research area in recent years. Both novel hand- MobileNetV2 [39] introduced the linear bottleneck and
craftedstructuresandalgorithmicneuralarchitecturesearch
invertedresidualstructureinordertomakeevenmoreeffi-
haveplayedimportantrolesinadvancingthisfield.
|     |     |     |     |     |     |     |     | cient layer | structures | by  | leveraging | the | low rank | nature of |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------- | ---------- | --- | ---------- | --- | -------- | --------- |
SqueezeNet[22]extensivelyuses1x1convolutionswith the problem. This structure is shown on Figure 3 and is
| squeeze | and expand | modules |     | primarily | focusing |     | on re- |     |     |     |     |     |     |     |
| ------- | ---------- | ------- | --- | --------- | -------- | --- | ------ | --- | --- | --- | --- | --- | --- | --- |
definedbya1x1expansionconvolutionfollowedbydepth-
ducing the number of parameters. More recent works wiseconvolutionsanda1x1projectionlayer.Theinputand
| shifts the | focus | from | reducing | parameters |     | to reducing |     |     |     |     |     |     |     |     |
| ---------- | ----- | ---- | -------- | ---------- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
outputareconnectedwitharesidualconnectionifandonly
| the number | of  | operations | (MAdds) |     | and the | actual | mea- |              |     |      |        |              |      |           |
| ---------- | --- | ---------- | ------- | --- | ------- | ------ | ---- | ------------ | --- | ---- | ------ | ------------ | ---- | --------- |
|            |     |            |         |     |         |        |      | if they have | the | same | number | of channels. | This | structure |
sured latency. MobileNetV1[19] employs depthwise sepa- maintainsacompactrepresentationattheinputandtheout-
rableconvolutiontosubstantiallyimprovecomputationef-
putwhileexpandingtoahigher-dimensionalfeaturespace
ficiency. MobileNetV2[39]expandsonthisbyintroducing internally to increase the expressiveness of nonlinear per-
| a resource-efficient |     | block | with | inverted | residuals |     | and lin- |     |     |     |     |     |     |     |
| -------------------- | --- | ----- | ---- | -------- | --------- | --- | -------- | --- | --- | --- | --- | --- | --- | --- |
channeltransformations.
| ear bottlenecks. |     | ShuffleNet[49] |     | utilizes | group | convolution |     |     |     |     |     |     |     |     |
| ---------------- | --- | -------------- | --- | -------- | ----- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- |
MnasNet[43]builtupontheMobileNetV2structureby
andchannelshuffleoperationstofurtherreducetheMAdds.
introducinglightweightattentionmodulesbasedonsqueeze
CondenseNet[21]learnsgroupconvolutionsatthetraining
|          |             |       |             |     |         |        |     | and excitation |     | into the | bottleneck | structure. | Note | that the |
| -------- | ----------- | ----- | ----------- | --- | ------- | ------ | --- | -------------- | --- | -------- | ---------- | ---------- | ---- | -------- |
| stage to | keep useful | dense | connections |     | between | layers | for |                |     |          |            |            |      |          |
squeezeandexcitationmoduleareintegratedinadifferent
| featurere-use. | ShiftNet[46]proposestheshiftoperationin- |     |     |     |     |     |     |                                               |     |     |     |     |     |     |
| -------------- | ---------------------------------------- | --- | --- | --- | --- | --- | --- | --------------------------------------------- | --- | --- | --- | --- | --- | --- |
|                |                                          |     |     |     |     |     |     | locationthanResNetbasedmodulesproposedin[20]. |     |     |     |     |     | The |
terleavedwithpoint-wiseconvolutionstoreplaceexpensive
moduleisplacedafterthedepthwisefiltersintheexpansion
spatialconvolutions.
inorderforattentiontobeappliedonthelargestrepresen-
| To automate |     | the architecture |     | design | process, | reinforce- |     |     |     |     |     |     |     |     |
| ----------- | --- | ---------------- | --- | ------ | -------- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
tationasshownonFigure4.
| ment learning | (RL) | was | first | introduced | to search |     | efficient |     |     |     |     |     |     |     |
| ------------- | ---- | --- | ----- | ---------- | --------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- |
architectureswithcompetitiveaccuracy[53,54,3,27,35]. ForMobileNetV3,weuseacombinationoftheselayers
A fully configurable search space can grow exponentially asbuildingblocksinordertobuildthemosteffectivemod-
largeandintractable. Soearlyworksofarchitecturesearch els. Layersarealsoupgradedwithmodifiedswishnonlin-
focusonthecelllevelstructuresearch,andthesamecellis earities[36,13,16]. Bothsqueezeandexcitationaswellas
reused in all layers. Recently, [43] explored a block-level theswishnonlinearityusethesigmoidwhichcanbeineffi-
hierarchicalsearchspaceallowingdifferentlayerstructures cient to compute as well challenging to maintain accuracy
at different resolution blocks of a network. To reduce in fixed point arithmetic so we replace this with the hard
thecomputationalcostofsearch,differentiablearchitecture sigmoid[2,11]asdiscussedinsection5.2.

Mobilenet V2: bottleneck with residual curacy changes much more dramatically with latency for
small models; therefore, we need a smaller weight factor
w =−0.15(vstheoriginalw =−0.07in[43])tocompen-
sate for the larger accuracy change for different latencies.
1 3x3
Relu6, Dwise Relu6, 1x1 Enhancedwiththisnewweightfactorw,westartanewar-
chitecturesearchfromscratchtofindtheinitialseedmodel
andthenapplyNetAdaptandotheroptimizationstoobtain
+ thefinalMobileNetV3-Smallmodel.
Figure3.MobileNetV2[39]layer(InvertedResidualandLinear 4.2.NetAdaptforLayer-wiseSearch
Bottleneck). Eachblockconsistsofnarrowinputandoutput(bot-
tleneck),whichdon’thavenonlinearity,followedbyexpansionto Thesecondtechniquethatweemployinourarchitecture
amuchhigher-dimensionalspaceandprojectiontotheoutput.The searchisNetAdapt[48].Thisapproachiscomplimentaryto
residualconnectsbottleneck(ratherthanexpansion). platform-awareNAS:itallowsfine-tuningofindividuallay-
ersinasequentialmanner,ratherthantryingtoinfercoarse
Mobilenet V3 block but global architecture. We refer to the original paper for
thefulldetails. Inshortthetechniqueproceedsasfollows:
1 3x3 1x1
1x1, NL Dwise, NL
1. Starts with a seed network architecture found by
platform-awareNAS.
Pool
⊗
F R C e , lu F h C ar , d-σ 2. Foreachstep:
+
Figure 4. MobileNetV2 + Squeeze-and-Excite [20]. In contrast
(a) Generate a set of new proposals. Each proposal
with [20] we apply the squeeze and excite in the residual layer.
represents a modification of an architecture that
Weusedifferentnonlinearitydependingonthelayer,seesection
generates at least δ reduction in latency com-
5.2fordetails.
paredtothepreviousstep.
(b) For each proposal we use the pre-trained model
4.NetworkSearch
fromthepreviousstepandpopulatethenewpro-
posedarchitecture, truncatingandrandomlyini-
Network search has shown itself to be a very powerful
tializing missing weights as appropriate. Fine-
tool for discovering and optimizing network architectures
tuneeachproposalforT stepstogetacoarsees-
[53, 43, 5, 48]. For MobileNetV3 we use platform-aware
timateoftheaccuracy.
NAStosearchfortheglobalnetworkstructuresbyoptimiz-
ing each network block. We then use the NetAdapt algo- (c) Selectedbestproposalaccordingtosomemetric.
rithm to search per layer for the number of filters. These
techniquesarecomplementaryandcanbecombinedtoef- 3. Iteratepreviousstepuntiltargetlatencyisreached.
fectively find optimized models for a given hardware plat-
In [48] the metric was to minimize the accuracy change.
form.
We modify this algorithm and minimize the ratio between
4.1.Platform-AwareNASforBlock-wiseSearch latency change and accuracy change. That is for all pro-
posals generated during each NetAdapt step, we pick one
Similar to [43], we employ a platform-aware neural ar- thatmaximizes: ∆Acc ,with∆latencysatisfyingthecon-
|∆latency|
chitecture approach to find the global network structures.
straint in 2(a). The intuition is that because our proposals
SinceweusethesameRNN-basedcontrollerandthesame
arediscrete,wepreferproposalsthatmaximizetheslopeof
factorizedhierarchicalsearchspace,wefindsimilarresults
thetrade-offcurve.
as[43]forLargemobilemodelswithtargetlatencyaround
Thisprocessisrepeateduntilthelatencyreachesitstar-
80ms. Therefore, we simply reuse the same MnasNet-A1
get,andthenwere-trainthenewarchitecturefromscratch.
[43]asourinitialLargemobilemodel,andthenapplyNe-
We use the same proposal generator as was used in [48]
tAdapt[48]andotheroptimizationsontopofit.
forMobilenetV2. Specifically,weallowthefollowingtwo
However, we observe the original reward design is not
typesofproposals:
optimized for small mobile models. Specifically, it uses a
multi-objective reward ACC(m)×[LAT(m)/TAR]w to 1. Reducethesizeofanyexpansionlayer;
approximate Pareto-optimal solutions, by balancing model
accuracy ACC(m) and latency LAT(m) for each model 2. Reduce bottleneck in all blocks that share the same
m based on the target latency TAR. We observe that ac- bottlenecksize-tomaintainresidualconnections.

| ForourexperimentsweusedT |     |     |     | =10000andfindthatwhile |     |     |     | Original Last Stage |     |     |     |     |
| ------------------------ | --- | --- | --- | ---------------------- | --- | --- | --- | ------------------- | --- | --- | --- | --- |
itincreasestheaccuracyoftheinitialfine-tuningofthepro-
|     |     |     |     |     |     |     |     | 1 x 1   C o n v | 3x 3   D C o nv | 1x1  C onv | 1 x 1   C o n v |          |
| --- | --- | --- | --- | --- | --- | --- | --- | --------------- | --------------- | ---------- | --------------- | -------- |
|     |     |     |     |     |     |     |     | B N             | B N             | B N        | B N             | 1x1 Conv |
posals,itdoesnothowever,changethefinalaccuracywhen H - S w is h H -S w is h H - S w is h 1000
|              |          |     |        |              |     |       |          | 160 | 960 | 960 | 320 | 1280 |
| ------------ | -------- | --- | ------ | ------------ | --- | ----- | -------- | --- | --- | --- | --- | ---- |
| trained from | scratch. |     | We set | δ = 0.01|L|, |     | where | L is the |     |     |     |     |      |
latencyoftheseedmodel.
Efficient Last Stage
5.NetworkImprovements 1 x 1 B   C N o n v 1 x 1   Co n v 1x1 Conv
|     |     |     |     |     |     |     |     | H - S w is h |        | H - S w is h |      |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------ | ------ | ------------ | ---- | --- |
|     |     |     |     |     |     |     |     |              |        | 1280         | 1000 |     |
|     |     |     |     |     |     |     |     | 160          | 996600 |              |      |     |
Inadditiontonetworksearch,wealsointroduceseveral
Figure5.Comparisonoforiginallaststageandefficientlaststage.
| new components |     | to the | model | to further | improve |     | the final |     |     |     |     |     |
| -------------- | --- | ------ | ----- | ---------- | ------- | --- | --------- | --- | --- | --- | --- | --- |
Thismoreefficientlaststageisabletodropthreeexpensivelayers
model. Weredesignthecomputionally-expensivelayersat
attheendofthenetworkatnolossofaccuracy.
| the beginning | and | the | end of | the network. |     | We also | intro- |     |     |     |     |     |
| ------------- | --- | --- | ------ | ------------ | --- | ------- | ------ | --- | --- | --- | --- | --- |
duceanewnonlinearity,h-swish,amodifiedversionofthe
recent swish nonlinearity, which is faster to compute and different nonlinearities to try and reduce redundancy. We
morequantization-friendly. settled on using the hard swish nonlinearity for this layer
|     |     |     |     |     |     |     |     | as it performed | as well | as other | nonlinearities | tested. We |
| --- | --- | --- | --- | --- | --- | --- | --- | --------------- | ------- | -------- | -------------- | ---------- |
5.1.RedesigningExpensiveLayers
wereabletoreducethenumberoffiltersto16whilemain-
|      |        |           |         |              |     |         |     | taining the | same accuracy | as  | 32 filters | using either ReLU |
| ---- | ------ | --------- | ------- | ------------ | --- | ------- | --- | ----------- | ------------- | --- | ---------- | ----------------- |
| Once | models | are found | through | architecture |     | search, | we  |             |               |     |            |                   |
observe that someof the last layers aswell as some of the or swish. This saves an additional 2 milliseconds and 10
| earlier layers | are | more | expensive | than | others. | We  | propose | millionMAdds. |     |     |     |     |
| -------------- | --- | ---- | --------- | ---- | ------- | --- | ------- | ------------- | --- | --- | --- | --- |
somemodificationstothearchitecturetoreducethelatency
5.2.Nonlinearities
| oftheseslowlayerswhilemaintainingtheaccuracy. |     |     |     |     |     |     | These |     |     |     |     |     |
| --------------------------------------------- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- |
modificationsareoutsideofthescopeofthecurrentsearch In[36,13,16]anonlinearitycalledswishwasintroduced
space. that when used as a drop-in replacement for ReLU, that
| The first | modification |     | reworks | how | the | last | few lay- |     |     |     |     |     |
| --------- | ------------ | --- | ------- | --- | --- | ---- | -------- | --- | --- | --- | --- | --- |
significantlyimprovestheaccuracyofneuralnetworks.The
ers of the network interact in order to produce the final nonlinearityisdefinedas
| features | more efficiently. |     | Current | models |     | based | on Mo- |     |     |     |     |     |
| -------- | ----------------- | --- | ------- | ------ | --- | ----- | ------ | --- | --- | --- | --- | --- |
bileNetV2’s inverted bottleneck structure and variants use swishx=x·σ(x)
| 1x1 convolution    |     | as a    | final layer | in   | order | to expand | to a       |            |                  |          |              |                |
| ------------------ | --- | ------- | ----------- | ---- | ----- | --------- | ---------- | ---------- | ---------------- | -------- | ------------ | -------------- |
|                    |     |         |             |      |       |           |            | While this | nonlinearity     | improves | accuracy,    | it comes with  |
| higher-dimensional |     | feature | space.      | This | layer | is        | critically |            |                  |          |              |                |
|                    |     |         |             |      |       |           |            | non-zero   | cost in embedded |          | environments | as the sigmoid |
importantinordertohaverichfeaturesforprediction.How-
functionismuchmoreexpensivetocomputeonmobilede-
ever,thiscomesatacostofextralatency.
|     |     |     |     |     |     |     |     | vices. Wedealwiththisproblemintwoways. |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | -------------------------------------- | --- | --- | --- | --- |
Toreducelatencyandpreservethehighdimensionalfea-
| tures, we | move | this layer | past | the | final average |     | pooling. |     |     |     |     |     |
| --------- | ---- | ---------- | ---- | --- | ------------- | --- | -------- | --- | --- | --- | --- | --- |
This final set of features is now computed at 1x1 spatial 1. Wereplacesigmoidfunctionwithitspiece-wiselinear
|            |         |        |         |             |     |     |         | hard analog: | ReLU6(x+3) | similar | to [11, | 44]. The minor |
| ---------- | ------- | ------ | ------- | ----------- | --- | --- | ------- | ------------ | ---------- | ------- | ------- | -------------- |
| resolution | instead | of 7x7 | spatial | resolution. |     | The | outcome |              |            | 6       |         |                |
ofthisdesignchoiceisthatthecomputationofthefeatures difference is we use ReLU6 rather than a custom clipping
becomesnearlyfreeintermsofcomputationandlatency. constant. Similarly,thehardversionofswishbecomes
| Once | the cost | of this | feature | generation |     | layer | has been |     |     |     |     |     |
| ---- | -------- | ------- | ------- | ---------- | --- | ----- | -------- | --- | --- | --- | --- | --- |
ReLU6(x+3)
mitigated, the previous bottleneck projection layer is no h-swish[x]=x
6
| longerneededtoreducecomputation. |     |     |     |     | Thisobservational- |     |     |     |     |     |     |     |
| -------------------------------- | --- | --- | --- | --- | ------------------ | --- | --- | --- | --- | --- | --- | --- |
lowsustoremovetheprojectionandfilteringlayersinthe Asimilarversionofhard-swishwasalsorecentlyproposed
previous bottleneck layer, further reducing computational in [2]. Thecomparisonofthesoftandhardversionofsig-
complexity. The original and optimized last stages can be moid and swish nonlinearities is shown in figure 6. Our
seeninfigure5. Theefficientlaststagereducesthelatency choice of constants was motivated by simplicity and be-
by7millisecondswhichis11%oftherunningtimeandre- ing a good match to the original smooth version. In our
ducesthenumberofoperationsby30millionsMAddswith experiments, we found hard-version of all these functions
almostnolossofaccuracy. Section6containsdetailedre- to have no discernible difference in accuracy, but multi-
| sults. |     |     |     |     |     |     |     | pleadvantagesfromadeploymentperspective. |     |     |     | First, opti- |
| ------ | --- | --- | --- | --- | --- | --- | --- | ---------------------------------------- | --- | --- | --- | ------------ |
Anotherexpensivelayeristheinitialsetoffilters. Cur- mizedimplementationsofReLU6areavailableonvirtually
rentmobilemodelstendtouse32filtersinafull3x3con- all software and hardware frameworks. Second, in quan-
volutiontobuildinitialfilterbanksforedgedetection. Of- tizedmode,iteliminatespotentialnumericalprecisionloss
ten these filters are mirror images of each other. We ex- causedbydifferentimplementationsoftheapproximatesig-
perimented with reducing the number of filters and using moid. Finally, in practice, h-swish can be implemented as

sigmoid vs h-sigmoid swish vs h-swish Input Operator expsize #out SE NL s
| 1.0   |     |       |            | 8   |         |       |     |           |           |              |     |     |          |     |
| ----- | --- | ----- | ---------- | --- | ------- | ----- | --- | --------- | --------- | ------------ | --- | --- | -------- | --- |
| 0 . 8 |     |       |            | 7   | swish   |       |     |           |           |              |     |     |          |     |
|       |     |       |            | 6   | h-swish |       |     | 2 2 4 2 × | 3         | c o n v 2 d  | -   | 1 6 | - H      | S 2 |
| 0 . 6 |     |       |            | 5   |         |       |     |           |           |              |     |     |          |     |
|       |     |       |            | 4   |         |       |     | 1 1 2 2 × | 1 6 bn    | e c k , 3 x3 | 1 6 | 1 6 | - RE     | 1   |
| 0 . 4 |     | s i g | m o id     | 3   |         |       |     |           |           |              |     |     |          |     |
| 0 . 2 |     |       |            | 2   |         |       |     | 1122×16   | bneck,3x3 |              | 64  | 24  | - RE     | 2   |
|       |     | h -   | s ig m oid | 1   |         |       |     | 562×24    |           |              |     |     |          |     |
| 0.0   |     |       |            | 0   |         |       |     |           | bneck,3x3 |              | 72  | 24  | - RE     | 1   |
| 6 4   | 2   | 0 2   | 4 6        | 8 6 | 4 2     | 0 2 4 | 6 8 | 562×24    |           |              |     |     | (cid:88) |     |
|       |     |       |            |     |         |       |     |           | bneck,5x5 |              | 72  | 40  | RE       | 2   |
Figure6.Sigmoidandswishnonlinearitiesandther“hard”coun- 282×40 bneck,5x5 120 40 (cid:88) RE 1
| terparts. |     |     |     |     |     |     |     | 282×40 | bneck,5x5 |     | 120 | 40  | (cid:88) RE | 1   |
| --------- | --- | --- | --- | --- | --- | --- | --- | ------ | --------- | --- | --- | --- | ----------- | --- |
|           |     |     |     |     |     |     |     | 282×40 | bneck,3x3 |     | 240 | 80  | - HS        | 2   |
|           |     |     |     |     |     |     |     | 142×80 | bneck,3x3 |     | 200 | 80  | - HS        | 1   |
apiece-wisefunctiontoreducethenumberofmemoryac- 142×80 bneck,3x3 184 80 - HS 1
|     |     |     |     |     |     |     |     | 142×80 | bneck,3x3 |     | 184 | 80  | - HS | 1   |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | --------- | --- | --- | --- | ---- | --- |
cessesdrivingthelatencycostdownsubstantially.
|     |     |     |     |     |     |     |     | 142×80  | bneck,3x3 |     | 480 | 112 | (cid:88) HS | 1   |
| --- | --- | --- | --- | --- | --- | --- | --- | ------- | --------- | --- | --- | --- | ----------- | --- |
|     |     |     |     |     |     |     |     | 142×112 | bneck,3x3 |     | 672 | 112 | (cid:88) HS | 1   |
(cid:88)
2. The cost of applying nonlinearity decreases as we go 142×112 bneck,5x5 672 160 HS 2
|     |     |     |     |     |     |     |     | 72×160 |           |     |     |     | (cid:88) |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | --------- | --- | --- | --- | -------- | --- |
|     |     |     |     |     |     |     |     |        | bneck,5x5 |     | 960 | 160 | HS       | 1   |
deeper into the network, since each layer activation mem- 72×160 (cid:88)
|               |        |       |      |                |     |        |       |        | bneck,5x5  |     | 960 | 160 | HS   | 1   |
| ------------- | ------ | ----- | ---- | -------------- | --- | ------ | ----- | ------ | ---------- | --- | --- | --- | ---- | --- |
| ory typically | halves | every | time | the resolution |     | drops. | Inci- | 72×160 |            |     |     |     |      |     |
|               |        |       |      |                |     |        |       |        | conv2d,1x1 |     | -   | 960 | - HS | 1   |
|               |        |       |      |                |     |        |       | 72×960 | pool,7x7   |     | -   | -   | -    | - 1 |
dentally,wefindthatmostofthebenefitsswisharerealized
|             |      |          |            |         |        |      |         | 12×960   | conv2d1x1,NBN |     | -                  | 1280 | - HS | 1       |
| ----------- | ---- | -------- | ---------- | ------- | ------ | ---- | ------- | -------- | ------------- | --- | ------------------ | ---- | ---- | ------- |
| by using    | them | only in  | the deeper | layers. | Thus   | in   | our ar- |          |               |     |                    |      |      |         |
|             |      |          |            |         |        |      |         | 12×1280  | conv2d1x1,NBN |     | -                  | k    | -    | - 1     |
| chitectures | we   | only use | h-swish    | at the  | second | half | of the  |          |               |     |                    |      |      |         |
|             |      |          |            |         |        |      |         | Table 1. | Specification | for | MobileNetV3-Large. |      | SE   | denotes |
model. Werefertothetables1and2forthepreciselayout.
|      |      |                      |     |         |     |                  |     | whetherthereisaSqueeze-And-Exciteinthatblock. |     |     |                            |     | NLdenotes |     |
| ---- | ---- | -------------------- | --- | ------- | --- | ---------------- | --- | --------------------------------------------- | --- | --- | -------------------------- | --- | --------- | --- |
| Even | with | these optimizations, |     | h-swish |     | still introduces |     |                                               |     |     |                            |     |           |     |
|      |      |                      |     |         |     |                  |     | thetypeofnonlinearityused.                    |     |     | Here,HSdenotesh-swishandRE |     |           |     |
some latency cost. However as we demonstrate in section denotesReLU. NBNdenotesnobatchnormalization. sdenotes
6theneteffectonaccuracyandlatencyispositivewithno
stride.
optimizationsandsubstantialwhenusinganoptimizedim-
plementationbasedonapiece-wisefunction. Input Operator expsize #out SE NL s
|     |     |     |     |     |     |     |     | 2242×3 | conv2d,3x3 |     | -   | 16  | - HS | 2   |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | ---------- | --- | --- | --- | ---- | --- |
5.3.Largesqueeze-and-excite
|          |     |      |        |                    |     |            |     | 1122×16 | bneck,3x3 |     | 16  | 16  | (cid:88) RE | 2   |
| -------- | --- | ---- | ------ | ------------------ | --- | ---------- | --- | ------- | --------- | --- | --- | --- | ----------- | --- |
|          |     |      |        |                    |     |            |     | 562×16  | bneck,3x3 |     | 72  | 24  | - RE        | 2   |
| In [43], | the | size | of the | squeeze-and-excite |     | bottleneck |     |         |           |     |     |     |             |     |
|          |     |      |        |                    |     |            |     | 282×24  | bneck,3x3 |     | 88  | 24  | - RE        | 1   |
was relative the size of the convolutional bottleneck. In- 282×24 (cid:88)
|     |     |     |     |     |     |     |     |        | bneck,5x5 |     | 96  | 40  | HS       | 2   |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | --------- | --- | --- | --- | -------- | --- |
|     |     |     |     |     |     |     |     | 142×40 |           |     |     |     | (cid:88) |     |
stead,wereplacethemalltofixedtobe1/4ofthenumber bneck,5x5 240 40 HS 1
|             |               |           |        |                 |           |           |        | 142×40 | bneck,5x5 |     | 240 | 40  | (cid:88) HS | 1   |
| ----------- | ------------- | --------- | ------ | --------------- | --------- | --------- | ------ | ------ | --------- | --- | --- | --- | ----------- | --- |
| of channels | in            | expansion | layer. | We              | find that | doing     | so in- |        |           |     |     |     |             |     |
|             |               |           |        |                 |           |           |        | 142×40 | bneck,5x5 |     | 120 | 48  | (cid:88) HS | 1   |
| creases     | the accuracy, |           | at the | modest increase |           | of number | of     |        |           |     |     |     |             |     |
|             |               |           |        |                 |           |           |        | 142×48 | bneck,5x5 |     | 144 | 48  | (cid:88) HS | 1   |
parameters,andnodiscerniblelatencycost. 142×48 bneck,5x5 288 96 (cid:88) HS 2
|     |     |     |     |     |     |     |     | 72×96 | bneck,5x5 |     | 576 | 96  | (cid:88) HS | 1   |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | --------- | --- | --- | --- | ----------- | --- |
5.4.MobileNetV3Definitions 72×96 bneck,5x5 576 96 (cid:88) HS 1
|     |     |     |     |     |     |     |     | 72×96 | conv2d,1x1 |     | -   | 576 | (cid:88) HS | 1   |
| --- | --- | --- | --- | --- | --- | --- | --- | ----- | ---------- | --- | --- | --- | ----------- | --- |
MobileNetV3 is defined as two models: MobileNetV3- 72×576 pool,7x7 - - - - 1
LargeandMobileNetV3-Small. Thesemodelsaretargeted 12×576 conv2d1x1,NBN - 1024 - HS 1
12×1024
athighandlowresourceusecasesrespectively.Themodels conv2d1x1,NBN - k - - 1
|     |     |     |     |     |     |     |     | Table 2. | Specification | for | MobileNetV3-Small. |     | See table | 1 for |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | ------------- | --- | ------------------ | --- | --------- | ----- |
arecreatedthroughapplyingplatform-awareNASandNe-
| tAdapt                            | for network | search |     | and incorporating |                  | the network |     | notation. |     |     |     |     |     |     |
| --------------------------------- | ----------- | ------ | --- | ----------------- | ---------------- | ----------- | --- | --------- | --- | --- | --- | --- | --- | --- |
| improvementsdefinedinthissection. |             |        |     |                   | Seetable1and2for |             |     |           |     |     |     |     |     |     |
fullspecificationofournetworks. susvariousmeasuresofresourceusagesuchaslatencyand
multiplyadds(MAdds).
6.Experiments
|                                       |     |              |     |            |             |             |         | 6.1.1 Trainingsetup |            |       |             |          |       |     |
| ------------------------------------- | --- | ------------ | --- | ---------- | ----------- | ----------- | ------- | ------------------- | ---------- | ----- | ----------- | -------- | ----- | --- |
| We present                            |     | experimental |     | results to | demonstrate |             | the ef- |                     |            |       |             |          |       |     |
| fectivenessofthenewMobileNetV3models. |     |              |     |            |             | Wereportre- |         |                     |            |       |             |          |       |     |
|                                       |     |              |     |            |             |             |         | We train            | our models | using | synchronous | training | setup | on  |
sultsonclassification,detectionandsegmentation. Wealso 4x4TPUPod[24]usingstandardtensorflowRMSPropOp-
reportvariousablationstudiestoshedlightontheeffectsof
timizerwith0.9momentum.Weusetheinitiallearningrate
variousdesigndecisions.
|     |     |     |     |     |     |     |     | of 0.1, with | batch      | size | 4096 (128 images |           | per chip), | and    |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------ | ---------- | ---- | ---------------- | --------- | ---------- | ------ |
|     |     |     |     |     |     |     |     | learning     | rate decay | rate | of 0.01 every    | 3 epochs. |            | We use |
6.1.Classification
dropoutof0.8,andl2weightdecay1e-5andthesameim-
As has become standard, we use ImageNet[38] for all age preprocessing as Inception [42]. Finally we use expo-
our classification experiments and compare accuracy ver- nentialmovingaveragewithdecay0.9999. Allourconvo-

Network Top-1 MAdds Params P-1 P-2 P-3 Network Top-1 P-1 P-2 P-3
| V3-Large1.0  |     | 75.2 | 219 | 5.4M |     | 51 61     | 44   |       |              |     |              |      |           |            |     |
| ------------ | --- | ---- | --- | ---- | --- | --------- | ---- | ----- | ------------ | --- | ------------ | ---- | --------- | ---------- | --- |
|              |     |      |     |      |     |           |      |       | V3-Large1.0  |     |              | 73.8 | 44 42.5   | 31.7       |     |
| V3-Large0.75 |     | 73.3 | 155 | 4.0M |     | 39 46     | 40   |       |              |     |              |      |           |            |     |
|              |     |      |     |      |     |           |      |       | V21.0        |     |              | 70.9 | 52 48.3   | 37.0       |     |
| MnasNet-A1   |     | 75.2 | 315 | 3.9M |     | 71 86     | 61   |       |              |     |              |      |           |            |     |
|              |     |      |     |      |     |           |      |       | V3-Small     |     |              | 64.9 | 15.5 14.9 | 10.7       |     |
| Proxyless[5] |     | 74.6 | 320 | 4.0M |     | 72 84     | 60   |       |              |     |              |      |           |            |     |
|              |     |      |     |      |     |           |      |       | V20.35       |     |              | 57.2 | 16.7 15.6 | 11.9       |     |
| V21.0        |     | 72.0 | 300 | 3.4M |     | 64 76     | 56   |       |              |     |              |      |           |            |     |
| V3-Small1.0  |     | 67.4 | 56  | 2.5M |     | 15.8 19.4 | 14.4 |       |              |     |              |      |           |            |     |
|              |     |      |     |      |     |           |      | Table | 4. Quantized |     | performance. | All  | latencies | are in ms. | The |
| V3-Small0.75 |     | 65.4 | 44  | 2.0M |     | 12.8 15.6 | 11.7 |       |              |     |              |      |           |            |     |
inferencelatencyismeasuredusingasinglelargecoreonthere-
| Mnas-small[43] |     | 64.9 | 65.1 | 1.9M |     | 20.3 24.2 | 17.2 |     |     |     |     |     |     |     |     |
| -------------- | --- | ---- | ---- | ---- | --- | --------- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
spectivePixel1/2/3device.
| V20.35 |     | 60.8 | 59.2 | 1.6M |     | 16.6 19.6 | 13.9 |     |     |     |     |     |     |     |     |
| ------ | --- | ---- | ---- | ---- | --- | --------- | ---- | --- | --- | --- | --- | --- | --- | --- | --- |
Table3.FloatingpointperformanceonthePixelfamilyofphones
Comparison for V3 large vs V3 small vs V2
| (P-n denotes | a   | Pixel-n | phone). | All latencies | are | in ms | and are |     | 80  |     |     |     |     |     |     |
| ------------ | --- | ------- | ------- | ------------- | --- | ----- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
MobilenetV3
measuredusingasinglelargecorewithabatchsizeofone.Top-1
|     |     |     |     |     |     |     |     |     | 75  |     |     | V3 large: 1/224 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --------------- | --- | --- | --- |
accuracyisonImageNet.
MobilenetV2
1-poT ,ycaruccA
70
V3 small: 1/224
lutionallayersusebatch-normalizationlayerswithaverage 65 MobilenetV3 large/multiplier
| decayof0.99. |     |     |     |     |     |     |     |     |     |     |     |     | MobilenetV3 small/multiplier |     |     |
| ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------------------------- | --- | --- |
60
MobilenetV3 large/resolution
MobilenetV3 small/resolution
55
| 6.1.2 Measurementsetup |     |     |     |     |     |     |     |     |     |     |     |     | MobilenetV2/multiplier |     |     |
| ---------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------------------- | --- | --- |
|                        |     |     |     |     |     |     |     |     | 50  |     |     |     | MobilenetV2/resolution |     |     |
TomeasurelatenciesweusestandardGooglePixelphones 0 10 20 30 40 50 60 70 80 90 100
Latency, Pixel 1
| and run | all networks |     | through | the standard |     | TFLite | Bench- |     |     |     |     |     |     |     |     |
| ------- | ------------ | --- | ------- | ------------ | --- | ------ | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
Figure7.PerformanceofMobileNetV3asafunctionofdifferent
| mark Tool. | We  | use | single-threaded |     | large | core in | all our |     |     |     |     |     |     |     |     |
| ---------- | --- | --- | --------------- | --- | ----- | ------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
measurements. We don’t report multi-core inference time, multipliersandresolutions.Inourexperimentswehaveusedmul-
|          |      |            |     |                |     |            |     | tipliers | 0.35, | 0.5, | 0.75, 1.0 | and 1.25, | with a | fixed resolution | of  |
| -------- | ---- | ---------- | --- | -------------- | --- | ---------- | --- | -------- | ----- | ---- | --------- | --------- | ------ | ---------------- | --- |
| since we | find | this setup | not | very practical |     | for mobile | ap- |          |       |      |           |           |        |                  |     |
224,andresolutions96,128,160,192,224and256withafixed
| plications. | We  | contributed | an  | atomic | h-swish | operator | to  |     |     |     |     |     |     |     |     |
| ----------- | --- | ----------- | --- | ------ | ------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
depthmultiplierof1.0.Bestviewedincolor.Top-1accuracyison
tensorflow lite, and it is now default in the latest version. ImageNetandlatencyisinms.
Weshowtheimpactofoptimizedh-swishonfigure9.
| 6.2.Results |     |         |        |              |     |            |     |             |     |     | Top-1      |     | P-1       | P-1(no-opt) |     |
| ----------- | --- | ------- | ------ | ------------ | --- | ---------- | --- | ----------- | --- | --- | ---------- | --- | --------- | ----------- | --- |
|             |     |         |        |              |     |            |     | V3-Large1.0 |     |     | 75.2       |     | 51.4      | 57.5        |     |
| As can      | be  | seen on | figure | 1 our models |     | outperform | the |             |     |     |            |     |           |             |     |
|             |     |         |        |              |     |            |     | ReLU        |     |     | 74.5(-.7%) |     | 50.5(-1%) | 50.5        |     |
currentstateoftheartsuchasMnasNet[43],ProxylessNas h-swish@16 75.4(+.2%) 53.5(+4%) 68.9
| [5] and     | MobileNetV2 |           | [39]. | We report | the    | floating | point |             |           |     |                 |     |                       |      |     |
| ----------- | ----------- | --------- | ----- | --------- | ------ | -------- | ----- | ----------- | --------- | --- | --------------- | --- | --------------------- | ---- | --- |
|             |             |           |       |           |        |          |       | h-swish@112 |           |     | 75.0(-.3%)      |     | 51(-0.5%)             | 54.4 |     |
| performance | on          | different | Pixel | phones    | in the | table    | 3. We |             |           |     |                 |     |                       |      |     |
|             |             |           |       |           |        |          |       | Table       | 5. Effect | of  | non-linearities |     | on MobileNetV3-Large. |      | In  |
includequantizationresultsintable4.
|           |     |         |     |             |     |             |     | h-swish@N,N |     | denotesthenumberofchannels,inthefirstlayer |     |     |     |     |     |
| --------- | --- | ------- | --- | ----------- | --- | ----------- | --- | ----------- | --- | ------------------------------------------ | --- | --- | --- | --- | --- |
| In figure | 7   | we show | the | MobileNetV3 |     | performance |     |             |     |                                            |     |     |     |     |     |
h-swish
|                       |      |          |               |     |                 |              |      | that    | has       | enabled. |          | The third | column      | shows the runtime |     |
| --------------------- | ---- | -------- | ------------- | --- | --------------- | ------------ | ---- | ------- | --------- | -------- | -------- | --------- | ----------- | ----------------- | --- |
| trade-offs            | as a | function | of multiplier |     | and resolution. |              | Note |         |           |          |          |           |             |                   |     |
|                       |      |          |               |     |                 |              |      | without | optimized |          | h-swish. | Top-1     | accuracy is | on ImageNet       | and |
| how MobileNetV3-Small |      |          | outperforms   |     | the             | MobileNetV3- |      |         |           |          |          |           |             |                   |     |
latencyisinms.
| Large with        | multiplier                              |      | scaled      | to match | the | performance | by  |                   |     |     |                               |     |     |     |     |
| ----------------- | --------------------------------------- | ---- | ----------- | -------- | --- | ----------- | --- | ----------------- | --- | --- | ----------------------------- | --- | --- | --- | --- |
| nearly3%.         | Ontheotherhand,resolutionprovidesaneven |      |             |          |     |             |     |                   |     |     |                               |     |     |     |     |
| better trade-offs |                                         | than | multiplier. | However, |     | it should   | be  |                   |     |     |                               |     |     |     |     |
|                   |                                         |      |             |          |     |             |     | 10%oftheruntime). |     |     | Optimizedh-swishonlyaddsanad- |     |     |     |     |
noted that resolution is often determined by the problem ditional1mscomparedtotraditionalReLU.
(e.g. segmentationanddetectionproblemgenerallyrequire
Figure8showstheefficientfrontierbasedonnonlinear-
| higher resolution), |     | and | thus can’t | always | be  | used as | a tun- |                            |     |     |     |                        |     |     |     |
| ------------------- | --- | --- | ---------- | ------ | --- | ------- | ------ | -------------------------- | --- | --- | --- | ---------------------- | --- | --- | --- |
|                     |     |     |            |        |     |         |        | itychoicesandnetworkwidth. |     |     |     | MobileNetV3usesh-swish |     |     |     |
ableparameter.
inthemiddleofthenetworkandclearlydominatesReLU.
|     |     |     |     |     |     |     |     | It      | is interesting | to       | note   | that adding | h-swish      | to the   | entire |
| --- | --- | --- | --- | --- | --- | --- | --- | ------- | -------------- | -------- | ------ | ----------- | ------------ | -------- | ------ |
|     |     |     |     |     |     |     |     | network | is             | slightly | better | than the    | interpolated | frontier | of     |
6.2.1 Ablationstudy
wideningthenetwork.
| Impactofnon-linearities |     |     | Intable5westudythechoice |     |     |     |     |     |     |     |     |     |     |     |     |
| ----------------------- | --- | --- | ------------------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ofwheretoinserth-swishnonlinearitiesaswellastheim-
provements of using an optimized implementation over a Impact of other components In figure 9 we show how
naive implementation. It can be seen that using an op- introduction of different components moved along the la-
timized implementation of h-swish saves 6ms (more than tency/accuracycurve.

Optimized h-swish H-swish without optimization Backbone mAP Latency(ms) Params(M) MAdds(B)
|                 | 76.5         |                  | 1.15 V3:76.3 |     |              |                  | 1.15 V3:76.3 |             |     |      |     |      |      |
| --------------- | ------------ | ---------------- | ------------ | --- | ------------ | ---------------- | ------------ | ----------- | --- | ---- | --- | ---- | ---- |
|                 |              |                  |              |     |              |                  |              | V1          |     | 22.2 | 228 | 5.1  | 1.3  |
| 1-poT ,ycaruccA | 76.0         |                  |              |     |              |                  |              | V2          |     | 22.1 | 162 | 4.3  | 0.80 |
|                 |              |                  |              |     |              |                  |              | MnasNet     |     | 23.0 | 174 | 4.88 | 0.84 |
|                 | 75.5         | h-swish@16:75.4  |              |     |              | h-swish@16:75.4  |              |             |     |      |     |      |      |
|                 |              | V3:75.2          |              |     |              | V3:75.2          |              | V3          |     | 22.0 | 137 | 4.97 | 0.62 |
|                 |              |                  |              |     |              |                  |              | V3†         |     | 22.0 | 119 | 3.22 | 0.51 |
|                 | 75.0         | h-swish@112:75.0 |              |     |              | h-swish@112:75.0 |              |             |     |      |     |      |      |
|                 |              |                  |              |     |              |                  |              | V20.35      |     | 13.7 | 66  | 0.93 | 0.16 |
|                 | 74.5         | ReLU:74.5        |              |     |              | ReLU:74.5        |              |             |     |      |     |      |      |
|                 |              |                  |              |     |              |                  |              | V20.5       |     | 16.6 | 79  | 1.54 | 0.27 |
|                 | 0.85 V3:74.3 |                  |              |     | 0.85 V3:74.3 |                  |              | MnasNet0.35 |     | 15.6 | 68  | 1.02 | 0.18 |
74.0
45 50 55 60 65 70 75 45 50 55 60 65 70 75 MnasNet0.5 18.5 85 1.68 0.29
Latency, Pixel 1
|     |     |     |     |     |     |     |     | V3-Small |     | 16.0 | 52  | 2.49 | 0.21 |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | --- | ---- | --- | ---- | ---- |
Figure8.Impactofh-swishvsReLUonlatencyforoptimizedand
|     |     |     |     |     |     |     |     | V3-Small† |     | 16.1 | 43  | 1.77 | 0.16 |
| --- | --- | --- | --- | --- | --- | --- | --- | --------- | --- | ---- | --- | ---- | ---- |
non-optimizedh-swish.Thecurveshowsafrontierofusingdepth
multiplier.Notethatplacingh-swishatalllayerswith80channels Table6.ObjectdetectionresultsofSSDLitewithdifferentback-
†:
|     |           |          |     |                 |     |          |              | bonesonCOCOtestset. |     |     | ChannelsintheblocksbetweenC4 |     |     |
| --- | --------- | -------- | --- | --------------- | --- | -------- | ------------ | ------------------- | --- | --- | ---------------------------- | --- | --- |
| or  | more (V3) | provides | the | best trade-offs |     | for both | optimized h- |                     |     |     |                              |     |     |
andC5arereducedbyafactorof2.
swishandnon-optimizedh-swish.Top-1accuracyisonImageNet
andlatencyisinms.
|     |     |     |                               |     |     |     |     | MobileNetV3                     | Segmentation Head |      |     |                             |     |
| --- | --- | --- | ----------------------------- | --- | --- | --- | --- | ------------------------------- | ----------------- | ---- | --- | --------------------------- | --- |
|     |     |     |                               |     |     |     |     | R 1/ e 4 solut 1 i / o 8 n 1/16 | 1/16 1x 1Be  CNL  | o nv |     | x UBpislianmeaprle 1x1 Conv | +   |
|     |     |     | Progression of V3 development |     |     |     |     |                                 | R                 | u    |     |                             |     |
128
|     | 76.4 |     |     |     |     |     |          |     |     |     |     | 128 | 19 1m9               |
| --- | ---- | --- | --- | --- | --- | --- | -------- | --- | --- | --- | --- | --- | -------------------- |
|     |      |     |     |     |     |     | +h-swish |     |     |     |     |     | SeSgem eanntatitcion |
ycaruccA tenegamI 76.2
|     |      |     |     | +h-swish:76.1 |     |     | non-opt:76.1 |     | S4t9rxid4e9= A[v1g6-,P 2o0o]l |          |             | UBpislianmeaprle |     |
| --- | ---- | --- | --- | ------------- | --- | --- | ------------ | --- | ----------------------------- | -------- | ----------- | ---------------- | --- |
|     | 76.0 |     |     |               |     |     |              |     |                               | 1x1 Conv | 128 Sigmoid |                  |     |
128
75.8
1x1 Conv
|     | 75.6 |     |     |     |     |     |     |     |     |     |     |     | 19  |
| --- | ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
+SE/4:75.5
|     | 75.4 |     |     |     |     |     |     | Figure10.BuildingonMobileNetV3,theproposedsegmentation |     |     |     |     |     |
| --- | ---- | --- | --- | --- | --- | --- | --- | ------------------------------------------------------ | --- | --- | --- | --- | --- |
+compact:75.2 +Netadapt:75.2 MnasNet:75.2 head, Lite R-ASPP, delivers fast semantic segmentation results
75.2
whilemixingfeaturesfrommultipleresolutions.
75.0
|     | 50  | 55  | 60  | 65  |     | 70 75 | 80  |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |
Latency, ms
Figure9.Impactofindividualcomponentsinthedevelopmentof
|     |     |     |     |     |     |     |     | higher than | MobileNetV2 |     | and | MnasNet while | being 35% |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------- | ----------- | --- | --- | ------------- | --------- |
MobileNetV3.Progressismeasuredbymovingupandtotheleft.
|     |     |     |     |     |     |     |     | faster. For | both | MobileNetV3 |     | models the channel | reduc- |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------- | ---- | ----------- | --- | ------------------ | ------ |
tiontrickcontributestoapproximately15%latencyreduc-
6.3.Detection tionwithnomAPloss,suggestingthatImagenetclassifica-
tionandCOCOobjectdetectionmaypreferdifferentfeature
|     | We use | MobileNetV3 |     | as a drop-in |     | replacement | for the |     |     |     |     |     |     |
| --- | ------ | ----------- | --- | ------------ | --- | ----------- | ------- | --- | --- | --- | --- | --- | --- |
extractorshapes.
| backbone |     | feature | extractor | in SSDLite |     | [39] and | compare |     |     |     |     |     |     |
| -------- | --- | ------- | --------- | ---------- | --- | -------- | ------- | --- | --- | --- | --- | --- | --- |
withotherbackbonenetworksonCOCOdataset[26].
6.4.SemanticSegmentation
FollowingMobileNetV2[39],weattachthefirstlayerof
SSDLite to the last feature extractor layer that has an out- Inthissubsection,weemployMobileNetV2[39]andthe
putstrideof16, andattachthesecondlayerofSSDLiteto proposed MobileNetV3 as network backbones for the task
the last feature extractor layer that has an output stride of of mobile semantic segmentation. Additionally, we com-
32. Followingthedetectionliterature,werefertothesetwo pare two segmentation heads. The first one, referred to as
|     |     |     |     | C4  | C5, |     |     |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
feature extractor layers as and respectively. For R-ASPP, was proposed in [39]. R-ASPP is a reduced de-
MobileNetV3-Large,C4istheexpansionlayerofthe13-th signoftheAtrousSpatialPyramidPoolingmodule[7,8,9],
bottleneck block. For MobileNetV3-Small, C4 is the ex- whichadoptsonlytwobranchesconsistingofa1×1con-
pansion layer of the 9-th bottleneck block. For both net- volution and a global-average pooling operation [29, 50].
works,C5isthelayerimmediatelybeforepooling. In this work, we propose another light-weight segmenta-
Weadditionallyreducethechannelcountsofallfeature
|     |     |     |     |     |     |     |     | tion head, | referred | to  | as Lite | R-ASPP (or LR-ASPP), | as  |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------- | -------- | --- | ------- | -------------------- | --- |
layersbetweenC4andC5by2.Thisisbecausethelastfew shown in Fig. 10. Lite R-ASPP, improving over R-ASPP,
layers of MobileNetV3 are tuned to output 1000 classes, deploys the global-average pooling in a fashion similar to
which may be redundant when transferred to COCO with theSqueeze-and-Excitationmodule[20], inwhichweem-
90classes. ployalargepoolingkernelwithalargestride(tosavesome
The results on COCO test set are given in Tab. 6. With computation)andonlyone1×1convolutioninthemodule.
the channel reduction, MobileNetV3-Large is 27% faster Weapplyatrousconvolution[18,40,33,6]tothelastblock
thanMobileNetV2withnearidenticalmAP.MobileNetV3- ofMobileNetV3toextractdenserfeatures,andfurtheradd
Small with channel reduction is also 2.4 and 0.5 mAP a skip connection [30] from low-level features to capture

moredetailedinformation. N Backbone RF2 SH F mIOU Params MAdds CPU(f) CPU(h)
We conduct the experiments on the Cityscapes dataset 1 V2 - × 256 72.84 2.11M 21.29B 3.90s 1.02s
|     |     |     |     |     |     |     |     | 2 V2 | (cid:88) | × 256 | 72.56 | 1.15M 13.68B | 3.03s | 793ms |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | -------- | ----- | ----- | ------------ | ----- | ----- |
[10]withmetricmIOU[14],andonlyexploitthe‘fine’an- 3 V2 (cid:88) (cid:88) 256 72.97 1.02M 12.83B 2.98s 786ms
notations. Weemploythesametrainingprotocolas[8,39]. 4 V2 (cid:88) (cid:88) 128 72.74 0.98M 12.57B 2.89s 766ms
Allourmodelsaretrainedfromscratchwithoutpretraining 5 V3 - × 256 72.64 3.60M 18.43B 3.55s 906ms
(cid:88)
|     |     |     |     |     |     |     |     | 6 V3 |     | × 256 | 71.91 | 1.76M 11.24B | 2.60s | 668ms |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | ----- | ----- | ------------ | ----- | ----- |
onImageNet[38],andareevaluatedwithasingle-scalein- 7 V3 (cid:88) (cid:88) 256 72.37 1.63M 10.33B 2.55s 659ms
(cid:88) (cid:88)
put. Similar to object detection, we observe that we could 8 V3 128 72.36 1.51M 9.74B 2.47s 657ms
|     |     |     |     |     |     |     |     | 9 V20.5 | (cid:88) | (cid:88) 128 | 68.57 | 0.28M 4.00B | 1.59s | 415ms |
| --- | --- | --- | --- | --- | --- | --- | --- | ------- | -------- | ------------ | ----- | ----------- | ----- | ----- |
reduce the channels in the last block of network backbone (cid:88) (cid:88)
|     |     |     |     |     |     |     |     | 10 V20.35 |     | 128 | 66.83 | 0.16M 2.54B | 1.27s | 354ms |
| --- | --- | --- | --- | --- | --- | --- | --- | --------- | --- | --- | ----- | ----------- | ----- | ----- |
byafactorof2withoutdegradingtheperformancesignif-
|          |          |     |            |     |          |     |          | 11 V3-Small       | (cid:88) | (cid:88) 128 | 68.38 | 0.47M 2.90B | 1.21s      | 327ms    |
| -------- | -------- | --- | ---------- | --- | -------- | --- | -------- | ----------------- | -------- | ------------ | ----- | ----------- | ---------- | -------- |
| icantly. | We think | it  | is because | the | backbone | is  | designed |                   |          |              |       |             |            |          |
|          |          |     |            |     |          |     |          | Table 7. Semantic |          | segmentation |       | results on  | Cityscapes | val set. |
for 1000 classes ImageNet image classification [38] while RF2: Reduce the Filters in the last block by a factor of 2. V2
there are only 19 classes on Cityscapes, implying there is 0.5andV20.35areMobileNetV2withdepthmultiplier=0.5and
|     |     |     |     |     |     |     |     | 0.35, respectively. |     | SH: Segmentation |     | Head, | where | × employs |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------------- | --- | ---------------- | --- | ----- | ----- | --------- |
somechannelredundancyinthebackbone.
theR-ASPPwhile(cid:88)employstheproposedLR-ASPP.F:Number
WereportourCityscapesvalidationsetresultsinTab.7.
As shown in the table, we observe that (1) reducing the of Filters used in the Segmentation Head. CPU (f): CPU time
|          |        |            |     |         |          |     |           | measured                               | on a single | large | core | of Pixel 3 | (floating | point) w.r.t. |
| -------- | ------ | ---------- | --- | ------- | -------- | --- | --------- | -------------------------------------- | ----------- | ----- | ---- | ---------- | --------- | ------------- |
| channels | in the | last block | of  | network | backbone |     | by a fac- |                                        |             |       |      |            |           |               |
|          |        |            |     |         |          |     |           | afull-resolutioninput(i.e.,1024×2048). |             |       |      |            | CPU(h):   | CPUtime       |
torof2significantlyimprovesthespeedwhilemaintaining
measuredw.r.t.ahalf-resolutioninput(i.e.,512×1024).Row8,
similarperformances(row1vs. row2, androw5vs. row and11areourMobileNetV3segmentationcandidates.
6),(2)theproposedsegmentationheadLR-ASPPisslightly
| faster than | R-ASPP           |        | [39] while  | performance |             | is           | improved |          |     |      |          |          |        |        |
| ----------- | ---------------- | ------ | ----------- | ----------- | ----------- | ------------ | -------- | -------- | --- | ---- | -------- | -------- | ------ | ------ |
| (row 2 vs.  | row              | 3, and | row         | 6 vs. row   | 7),         | (3) reducing | the      |          |     |      |          |          |        |        |
|             |                  |        |             |             |             |              |          | Backbone | OS  | mIOU | MAdds(f) | MAdds(h) | CPU(f) | CPU(h) |
| filters in  | the segmentation |        | head        | from        | 256         | to 128       | improves |          |     |      |          |          |        |        |
|             |                  |        |             |             |             |              |          | V3       | 16  | 72.6 | 9.74B    | 2.48B    | 2.47s  | 657ms  |
| the speed   | at the           | cost   | of slightly | worse       | performance |              | (row 3   |          |     |      |          |          |        |        |
|             |                  |        |             |             |             |              |          | V3       | 32  | 72.0 | 7.74B    | 1.98B    | 2.06s  | 534ms  |
vs. row 4, and row 7 vs. row 8), (4) when employing the V3-Small 16 69.4 2.90B 0.74B 1.21s 327ms
same setting, MobileNetV3 model variants attain similar V3-Small 32 68.3 2.06B 0.53B 1.03s 275ms
performancewhilebeingslightlyfasterthanMobileNetV2 ESPNetv2[32] - 66.2 - 2.7B - -
|              |        |       |         |         |                   |     |          | CCC2[34]     | -   | 62.0 | -   | 3.15B | -   | -   |
| ------------ | ------ | ----- | ------- | ------- | ----------------- | --- | -------- | ------------ | --- | ---- | --- | ----- | --- | --- |
| counterparts | (row   | 1     | vs. row | 5, row  | 2 vs.             | row | 6, row 3 |              |     |      |     |       |     |     |
|              |        |       |         |         |                   |     |          | ESPNetv1[31] | -   | 60.3 | -   | 4.5B  | -   | -   |
| vs. row      | 7, and | row 4 | vs. row | 8), (5) | MobileNetV3-Small |     |          |              |     |      |     |       |     |     |
Table8.SemanticsegmentationresultsonCityscapestestset.OS:
attainssimilarperformanceasMobileNetV2-0.5whilebe- OutputStride,theratioofinputimagespatialresolutiontoback-
ingfaster,and(6)MobileNetV3-Smallissignificantlybet- boneoutputresolution. WhenOS=16,atrousconvolutionisap-
|     |     |     |     |     |     |     |     | plied in the | last block | of  | backbone. | When | OS = 32, | no atrous |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------ | ---------- | --- | --------- | ---- | -------- | --------- |
terthanMobileNetV2-0.35whileyieldingsimilarspeed.
Tab.8showsourCityscapestestsetresults.Oursegmen- convolutionisused.MAdds(f):Multiply-Addsmeasuredw.r.t.a
tationmodelswithMobileNetV3asnetworkbackboneout- full-resolutioninput(i.e.,1024×2048). MAdds(h): Multiply-
|          |          |        |              |       |       |          |        | Addsmeasuredw.r.t.    |          | ahalf-resolutioninput(i.e.,512×1024).  |     |                |      |            |
| -------- | -------- | ------ | ------------ | ----- | ----- | -------- | ------ | --------------------- | -------- | -------------------------------------- | --- | -------------- | ---- | ---------- |
| performs | ESPNetv2 |        | [32], CCC2   | [34], | and   | ESPNetv1 | [32]   |                       |          |                                        |     |                |      |            |
|          |          |        |              |       |       |          |        | CPU (f):              | CPU time | measured                               | on  | a single large | core | of Pixel 3 |
| by 6.4%, | 10.6%,   | 12.3%, | respectively |       | while | being    | faster |                       |          |                                        |     |                |      |            |
|          |          |        |              |       |       |          |        | (floatingpoint)w.r.t. |          | afull-resolutioninput(i.e.,1024×2048). |     |                |      |            |
in terms of MAdds. The performance drops slightly by CPU(h): CPUtimemeasuredw.r.t. ahalf-resolutioninput(i.e.,
0.6%whennotemployingtheatrousconvolutiontoextract
512×1024).ESPNet[31,32]andCCC2[34]takehalfresolution
| dense feature | maps | in  | the last | block | of MobileNetV3, |     | but |     |     |     |     |     |     |     |
| ------------- | ---- | --- | -------- | ----- | --------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
inputs,whileourmodelsdirectlytakefull-resolutioninputs.
thespeedisimprovedto1.98B(forhalf-resolutioninputs),
| which is | 1.36, | 1.59, | and 2.27 | times | faster | than ESPNetv2, |     |     |     |     |     |     |     |     |
| -------- | ----- | ----- | -------- | ----- | ------ | -------------- | --- | --- | --- | --- | --- | --- | --- | --- |
CCC2,andESPNetv1,respectively.Furthermore,ourmod-
elswithMobileNetV3-Smallasnetworkbackbonestillout- ficientmannerintroducingthemintothemobilemodeldo-
performsallofthembyatleastahealthymarginof2.1%. main as effective tools. We also introduced a new form of
lightweightsegmentationdecoderscalledLR-ASPP.While
7.Conclusionsandfuturework itremainsanopenquestionofhowbesttoblendautomatic
|         |       |     |            |             |     |       |     | search techniques |     | with | human | intuition, | we are | pleased to |
| ------- | ----- | --- | ---------- | ----------- | --- | ----- | --- | ----------------- | --- | ---- | ----- | ---------- | ------ | ---------- |
| In this | paper | we  | introduced | MobileNetV3 |     | Large | and |                   |     |      |       |            |        |            |
presentthesefirstpositiveresultsandwillcontinuetorefine
| Small models |     | demonstrating |     | new | state of | the art | in mo- |     |     |     |     |     |     |     |
| ------------ | --- | ------------- | --- | --- | -------- | ------- | ------ | --- | --- | --- | --- | --- | --- | --- |
methodsasfuturework.
| bile classification, |     | detection |     | and segmentation. |     |     | We have |     |     |     |     |     |     |     |
| -------------------- | --- | --------- | --- | ----------------- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
describedoureffortstoharnessmultiplenetworkarchitec- Acknowledgements: We would like to thank Andrey
ture search algorithms as well as advances in network de- Zhmoginov, Dmitry Kalenichenko, Menglong Zhu, Jon
sign to deliver the next generation of mobile models. We Shlens, Xiao Zhang, Benoit Jacob, Alex Stark, Achille
havealsoshownhowtoadaptnonlinearitieslikeswishand BrightonandSergeyIoffeforhelpfulfeedbackanddiscus-
| applysqueezeandexciteinaquantizationfriendlyandef- |     |     |     |     |     |     |     | sion. |     |     |     |     |     |     |
| -------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- |

References sign through platform-aware model adaptation. CoRR,
|             |        |        |          |      |         |        | abs/1812.08934,2018. |          |      | 2       |     |             |     |          |
| ----------- | ------ | ------ | -------- | ---- | ------- | ------ | -------------------- | -------- | ---- | ------- | --- | ----------- | --- | -------- |
| [1] Mart´ın | Abadi, | Ashish | Agarwal, | Paul | Barham, | Eugene |                      |          |      |         |     |             |     |          |
|             |        |        |          |      |         |        | [13] Stefan          | Elfwing, | Eiji | Uchibe, | and | Kenji Doya. |     | Sigmoid- |
Brevdo,ZhifengChen,CraigCitro,GregS.Corrado,Andy
|        |         |                |     |        |        |           | weighted | linear           | units | for       | neural network | function |                 | approxi- |
| ------ | ------- | -------------- | --- | ------ | ------ | --------- | -------- | ---------------- | ----- | --------- | -------------- | -------- | --------------- | -------- |
| Davis, | Jeffrey | Dean, Matthieu |     | Devin, | Sanjay | Ghemawat, |          |                  |       |           |                |          |                 |          |
|        |         |                |     |        |        |           | mation   | in reinforcement |       | learning. |                | CoRR,    | abs/1702.03118, |          |
IanGoodfellow,AndrewHarp,GeoffreyIrving,MichaelIs-
|      |          |            |             |        |         |      | 2017. | 2,4 |     |     |     |     |     |     |
| ---- | -------- | ---------- | ----------- | ------ | ------- | ---- | ----- | --- | --- | --- | --- | --- | --- | --- |
| ard, | Yangqing | Jia, Rafal | Jozefowicz, | Lukasz | Kaiser, | Man- |       |     |     |     |     |     |     |     |
[14] MarkEveringham,S.M.AliEslami,LucVanGool,Christo-
| junath | Kudlur, | Josh Levenberg, |         | Dan Mane´,  | Rajat | Monga,    |                                              |     |     |     |     |                 |     |       |
| ------ | ------- | --------------- | ------- | ----------- | ----- | --------- | -------------------------------------------- | --- | --- | --- | --- | --------------- | --- | ----- |
|        |         |                 |         |             |       |           | pherK.I.Williams,JohnWinn,andAndrewZisserma. |     |     |     |     |                 |     | The   |
| Sherry | Moore,  | Derek           | Murray, | Chris Olah, | Mike  | Schuster, |                                              |     |     |     |     |                 |     |       |
|        |         |                 |         |             |       |           | pascalvisualobjectclasseschallenge           |     |     |     |     | aretrospective. |     | IJCV, |
JonathonShlens,BenoitSteiner,IlyaSutskever,KunalTal-
|     |     |     |     |     |     |     | 2014. | 7   |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |
war,PaulTucker,VincentVanhoucke,VijayVasudevan,Fer-
nanda Vie´gas, Oriol Vinyals, Pete Warden, Martin Watten- [15] Yihui He and Song Han. AMC: automated deep compres-
sionandaccelerationwithreinforcementlearning.InECCV,
berg,MartinWicke,YuanYu,andXiaoqiangZheng.Tensor-
|       |                                               |     |     |     |     |     | 2018. | 2   |     |     |     |     |     |     |
| ----- | --------------------------------------------- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |
| Flow: | Large-scalemachinelearningonheterogeneoussys- |     |     |     |     |     |       |     |     |     |     |     |     |     |
tems,2015. Softwareavailablefromtensorflow.org. 1 [16] DanHendrycksandKevinGimpel. Bridgingnonlinearities
|                |     |                    |     |          |              |     | and                       | stochastic | regularizers |     | with gaussian | error | linear | units. |
| -------------- | --- | ------------------ | --- | -------- | ------------ | --- | ------------------------- | ---------- | ------------ | --- | ------------- | ----- | ------ | ------ |
| [2] R. Avenash |     | and P. Vishawanth. |     | Semantic | segmentation | of  |                           |            |              |     |               |       |        |        |
|                |     |                    |     |          |              |     | CoRR,abs/1606.08415,2016. |            |              |     | 2,4           |       |        |        |
satelliteimagesusingamodifiedcnnwithhard-swishacti-
|                 |     |                   |     |     |     |     | [17] GeoffreyHinton,OriolVinyals,andJeffreyDean. |     |     |     |     |     |     | Distilling |
| --------------- | --- | ----------------- | --- | --- | --- | --- | ------------------------------------------------ | --- | --- | --- | --- | --- | --- | ---------- |
| vationfunction. |     | InVISIGRAPP,2019. |     | 2,4 |     |     |                                                  |     |     |     |     |     |     |            |
InNIPSDeepLearning
[3] Bowen Baker, Otkrist Gupta, Nikhil Naik, and Ramesh theknowledgeinaneuralnetwork.
|                    |                                               |                           |                           |               |     |            | andRepresentationLearningWorkshop,2015. |               |                  |          |        |                    | 2          |      |
| ------------------ | --------------------------------------------- | ------------------------- | ------------------------- | ------------- | --- | ---------- | --------------------------------------- | ------------- | ---------------- | -------- | ------ | ------------------ | ---------- | ---- |
| Raskar.            | Designingneuralnetworkarchitecturesusingrein- |                           |                           |               |     |            |                                         |               |                  |          |        |                    |            |      |
|                    |                                               |                           |                           |               |     |            | [18] Matthias                           | Holschneider, |                  | Richard  |        | Kronland-Martinet, |            | Jean |
| forcementlearning. |                                               | CoRR,abs/1611.02167,2016. |                           |               |     | 2          |                                         |               |                  |          |        |                    |            |      |
|                    |                                               |                           |                           |               |     |            | Morlet,                                 | and           | Ph Tchamitchian. |          | A      | real-time          | algorithm  | for  |
| [4] Cristian       | Buciluaˇ,                                     | Rich                      | Caruana,                  | and Alexandru |     | Niculescu- |                                         |               |                  |          |        |                    |            |      |
|                    |                                               |                           |                           |               |     |            | signal                                  | analysis      | with             | the help | of the | wavelet            | transform. | In   |
| Mizil.             | Modelcompression.                             |                           | InProceedingsofthe12thACM |               |     |            |                                         |               |                  |          |        |                    |            |      |
Wavelets:Time-FrequencyMethodsandPhaseSpace,pages
SIGKDDInternationalConferenceonKnowledgeDiscovery
|     |     |     |     |     |     |     | 289–297.SpringerBerlinHeidelberg,1989. |     |     |     |     |     | 7   |     |
| --- | --- | --- | --- | --- | --- | --- | -------------------------------------- | --- | --- | --- | --- | --- | --- | --- |
andDataMining,KDD’06,pages535–541,NewYork,NY,
|               |             |      |          |      |               |     | [19] Andrew             | G.  | Howard, | Menglong |             | Zhu, Bo           | Chen, | Dmitry |
| ------------- | ----------- | ---- | -------- | ---- | ------------- | --- | ----------------------- | --- | ------- | -------- | ----------- | ----------------- | ----- | ------ |
| USA,2006.ACM. |             | 2    |          |      |               |     |                         |     |         |          |             |                   |       |        |
|               |             |      |          |      |               |     | Kalenichenko,           |     | Weijun  | Wang,    | Tobias      | Weyand,           | Marco | An-    |
| [5] Han       | Cai, Ligeng | Zhu, | and Song | Han. | Proxylessnas: | Di- |                         |     |         |          |             |                   |       |        |
|               |             |      |          |      |               |     | dreetto,andHartwigAdam. |     |         |          | Mobilenets: | Efficientconvolu- |       |        |
rectneuralarchitecturesearchontargettaskandhardware.
tionalneuralnetworksformobilevisionapplications.CoRR,
| CoRR,abs/1812.00332,2018.   |     |              |             | 2,3,6                |         |           |                      |                          |     |         |                        |       |     |      |
| --------------------------- | --- | ------------ | ----------- | -------------------- | ------- | --------- | -------------------- | ------------------------ | --- | ------- | ---------------------- | ----- | --- | ---- |
|                             |     |              |             |                      |         |           | abs/1704.04861,2017. |                          |     | 2       |                        |       |     |      |
| [6] Liang-Chieh             |     | Chen, George | Papandreou, |                      | Iasonas | Kokkinos, |                      |                          |     |         |                        |       |     |      |
|                             |     |              |             |                      |         |           | [20] J. Hu,          | L. Shen,                 | and | G. Sun. | Squeeze-and-Excitation |       |     | Net- |
| KevinMurphy,andAlanLYuille. |     |              |             | Semanticimagesegmen- |         |           |                      |                          |     |         |                        |       |     |      |
|                             |     |              |             |                      |         |           | works.               | ArXive-prints,Sept.2017. |     |         |                        | 2,3,7 |     |      |
tationwithdeepconvolutionalnetsandfullyconnectedcrfs.
[21] GaoHuang,ShichenLiu,LaurensvanderMaaten,andKil-
| InICLR,2015. |     | 7   |     |     |     |     |     |     |     |     |     |     |     |     |
| ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ianQ.Weinberger.Condensenet:Anefficientdensenetusing
| [7] Liang-Chieh |     | Chen, George | Papandreou, |     | Iasonas | Kokkinos, |     |     |     |     |     |     |     |     |
| --------------- | --- | ------------ | ----------- | --- | ------- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
learnedgroupconvolutions.CoRR,abs/1711.09224,2017.2
KevinMurphy,andAlanLYuille.Deeplab:Semanticimage
[22] ForrestN.Iandola,MatthewW.Moskewicz,KhalidAshraf,
segmentationwithdeepconvolutionalnets,atrousconvolu-
|                             |     |     |             |     |     |     | SongHan,WilliamJ.Dally,andKurtKeutzer. |     |          |      |     |       | Squeezenet: |     |
| --------------------------- | --- | --- | ----------- | --- | --- | --- | -------------------------------------- | --- | -------- | ---- | --- | ----- | ----------- | --- |
| tion,andfullyconnectedcrfs. |     |     | TPAMI,2017. |     | 7   |     |                                        |     |          |      |     |       |             |     |
|                             |     |     |             |     |     |     | Alexnet-level                          |     | accuracy | with | 50x | fewer | parameters  | and |
[8] Liang-ChiehChen,GeorgePapandreou,FlorianSchroff,and
|              |     |                                        |     |     |     |     | <1mbmodelsize. |     |     | CoRR,abs/1602.07360,2016. |     |     | 2   |     |
| ------------ | --- | -------------------------------------- | --- | --- | --- | --- | -------------- | --- | --- | ------------------------- | --- | --- | --- | --- |
| HartwigAdam. |     | Rethinkingatrousconvolutionforsemantic |     |     |     |     |                |     |     |                           |     |     |     |     |
[23] BenoitJacob,SkirmantasKligys,BoChen,MenglongZhu,
| imagesegmentation. |     | CoRR,abs/1706.05587,2017. |     |     |     | 7,8 |     |     |     |     |     |     |     |     |
| ------------------ | --- | ------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
MatthewTang,AndrewHoward,HartwigAdam,andDmitry
[9] Liang-ChiehChen,YukunZhu,GeorgePapandreou,Florian Kalenichenko. Quantizationandtrainingofneuralnetworks
| Schroff,                                          | and | Hartwig Adam. |     | Encoder-decoder |     | with atrous |                                               |     |             |     |        |             |             |     |
| ------------------------------------------------- | --- | ------------- | --- | --------------- | --- | ----------- | --------------------------------------------- | --- | ----------- | --- | ------ | ----------- | ----------- | --- |
|                                                   |     |               |     |                 |     |             | forefficientinteger-arithmetic-onlyinference. |     |             |     |        |             | InTheIEEE   |     |
| separableconvolutionforsemanticimagesegmentation. |     |               |     |                 |     | In          |                                               |     |             |     |        |             |             |     |
|                                                   |     |               |     |                 |     |             | Conference                                    |     | on Computer |     | Vision | and Pattern | Recognition |     |
| ECCV,2018.                                        |     | 7             |     |                 |     |             |                                               |     |             |     |        |             |             |     |
|                                                   |     |               |     |                 |     |             | (CVPR),June2018.                              |     |             | 2   |        |             |             |     |
[10] Marius Cordts, Mohamed Omran, Sebastian Ramos, Timo [24] Norman P. Jouppi, Cliff Young, Nishant Patil, David A.
| Rehfeld, | Markus | Enzweiler, |           | Rodrigo  | Benenson, | Uwe        |            |        |          |     |          |        |       |        |
| -------- | ------ | ---------- | --------- | -------- | --------- | ---------- | ---------- | ------ | -------- | --- | -------- | ------ | ----- | ------ |
|          |        |            |           |          |           |            | Patterson, | Gaurav | Agrawal, |     | Raminder | Bajwa, | Sarah | Bates, |
| Franke,  | Stefan | Roth,      | and Bernt | Schiele. | The       | cityscapes |            |        |          |     |          |        |       |        |
SureshBhatia,NanBoden,AlBorchers,RickBoyle,Pierre-
| datasetforsemanticurbansceneunderstanding. |     |     |     |     |     | InCVPR, |     |     |     |     |     |     |     |     |
| ------------------------------------------ | --- | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
lucCantin,CliffordChao,ChrisClark,JeremyCoriell,Mike
| 2016. | 7   |     |     |     |     |     | Daley,MattDau,JeffreyDean,BenGelb,TaraVazirGhaem- |     |     |     |     |     |     |     |
| ----- | --- | --- | --- | --- | --- | --- | ------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- |
[11] Matthieu Courbariaux, Yoshua Bengio, and Jean-Pierre maghami,RajendraGottipati,WilliamGulland,RobertHag-
| David. | Binaryconnect: |     | Trainingdeepneuralnetworkswith |     |     |     |       |         |     |          |          |      |     |        |
| ------ | -------------- | --- | ------------------------------ | --- | --- | --- | ----- | ------- | --- | -------- | -------- | ---- | --- | ------ |
|        |                |     |                                |     |     |     | mann, | Richard | C.  | Ho, Doug | Hogberg, | John | Hu, | Robert |
binaryweightsduringpropagations.CoRR,abs/1511.00363,
Hundt,DanHurt,JulianIbarz,AaronJaffey,AlekJaworski,
2015. 2,4 Alexander Kaplan, Harshit Khaitan, Andy Koch, Naveen
[12] Xiaoliang Dai, Peizhao Zhang, Bichen Wu, Hongxu Yin, Kumar,SteveLacy,JamesLaudon,JamesLaw,DiemthuLe,
FeiSun,YanghanWang,MaratDukhan,YunqingHu,Yim- ChrisLeary, ZhuyuanLiu, KyleLucke, AlanLundin, Gor-
ing Wu, Yangqing Jia, Peter Vajda, Matt Uyttendaele, and don MacKean, Adriana Maggiore, Maire Mahony, Kieran
Niraj K. Jha. Chamnet: Towards efficient network de- Miller, Rahul Nagarajan, Ravi Narayanaswami, Ray Ni,

Kathy Nix, Thomas Norrie, Mark Omernick, Narayana AdityaKhosla,MichaelBernstein, AlexanderC.Berg, and
Penukonda,AndyPhelps,JonathanRoss,AmirSalek,Emad LiFei-Fei.Imagenetlargescalevisualrecognitionchallenge.
Samadiani, Chris Severn, Gregory Sizikov, Matthew Snel- Int.J.Comput.Vision,115(3):211–252,Dec.2015. 5,8
ham,JedSouter,DanSteinberg,AndySwing,MercedesTan, [39] MarkSandler,AndrewG.Howard,MenglongZhu,Andrey
GregoryThorson,BoTian,HoriaToma,ErickTuttle,Vijay Zhmoginov,andLiang-ChiehChen. Mobilenetv2: Inverted
Vasudevan,RichardWalter,WalterWang,EricWilcox,and residualsandlinearbottlenecks.mobilenetworksforclassifi-
Doe Hyun Yoon. In-datacenter performance analysis of a cation,detectionandsegmentation. CoRR,abs/1801.04381,
tensorprocessingunit. CoRR,abs/1704.04760,2017. 5 2018. 2,3,6,7,8
[25] Raghuraman Krishnamoorthi. Quantizing deep convolu- [40] PierreSermanet,DavidEigen,XiangZhang,Michae¨lMath-
tionalnetworksforefficientinference:Awhitepaper.CoRR, ieu, Rob Fergus, and Yann LeCun. Overfeat: Integrated
abs/1806.08342,2018. 2 recognition, localization and detection using convolutional
[26] Tsung-YiLin,MichaelMaire,SergeBelongie,JamesHays, networks. arXiv:1312.6229,2013. 7
PietroPerona,DevaRamanan,PiotrDolla´r,andCLawrence [41] Daniel Soudry, Itay Hubara, and Ron Meir. Expecta-
Zitnick. MicrosoftCOCO:Commonobjectsincontext. In tionbackpropagation: Parameter-freetrainingofmultilayer
ECCV,2014. 7 neural networks with continuous or discrete weights. In
[27] ChenxiLiu,BarretZoph,JonathonShlens,WeiHua,Li-Jia ZoubinGhahramani,MaxWelling,CorinnaCortes,NeilD.
Li, Li Fei-Fei, Alan L. Yuille, Jonathan Huang, and Kevin Lawrence, and Kilian Q. Weinberger, editors, NIPS, pages
Murphy. Progressive neural architecture search. CoRR, 963–971,2014. 2
abs/1712.00559,2017. 2 [42] Christian Szegedy, Sergey Ioffe, and Vincent Vanhoucke.
[28] HanxiaoLiu,KarenSimonyan,andYimingYang. DARTS: Inception-v4, inception-resnet and the impact of residual
differentiable architecture search. CoRR, abs/1806.09055, connectionsonlearning. CoRR,abs/1602.07261,2016. 5
2018. 2 [43] MingxingTan, BoChen, RuomingPang, VijayVasudevan,
[29] Wei Liu, Andrew Rabinovich, and Alexander C. Berg. andQuocV.Le. Mnasnet: Platform-awareneuralarchitec-
Parsenet: Looking wider to see better. CoRR, turesearchformobile. CoRR,abs/1807.11626,2018. 2,3,
abs/1506.04579,2015. 7 5,6
[30] JonathanLong,EvanShelhamer,andTrevorDarrell. Fully [44] SPSE the Society for Imaging Science, Technology, Soci-
convolutional networks for semantic segmentation. In etyofPhoto-opticalInstrumentationEngineers,andTechni-
CVPR,2015. 7 calAssociationoftheGraphicArts. CurvesandSurfacesin
[31] SachinMehta,MohammadRastegari,AnatCaspi,LindaG. ComputerVisionandGraphics.Numberv.1610inProceed-
Shapiro, and Hannaneh Hajishirzi. Espnet: Efficient spa- ingsofSPIE–theInternationalSocietyforOpticalEngineer-
tial pyramid of dilated convolutions for semantic segmen- ing.SPIE,1992. 4
tation. In Computer Vision - ECCV 2018 - 15th European [45] BichenWu,XiaoliangDai,PeizhaoZhang,YanghanWang,
Conference,Munich,Germany,September8-14,2018,Pro- FeiSun,YimingWu,YuandongTian,PeterVajda,Yangqing
ceedings,PartX,pages561–580,2018. 8 Jia, and Kurt Keutzer. Fbnet: Hardware-aware efficient
[32] SachinMehta,MohammadRastegari,LindaG.Shapiro,and convnetdesignviadifferentiableneuralarchitecturesearch.
HannanehHajishirzi. Espnetv2: Alight-weight, poweref- CoRR,abs/1812.03443,2018. 2
ficient, and general purpose convolutional neural network. [46] BichenWu,AlvinWan,XiangyuYue,PeterH.Jin,Sicheng
CoRR,abs/1811.11431,2018. 8 Zhao, Noah Golmant, Amir Gholaminejad, Joseph Gonza-
[33] George Papandreou, Iasonas Kokkinos, and Pierre-Andre lez, and Kurt Keutzer. Shift: A zero flop, zero parameter
Savalle. Modeling local and global deformations in deep alternativetospatialconvolutions. CoRR,abs/1711.08141,
learning: Epitomicconvolution, multipleinstancelearning, 2017. 2
andslidingwindowdetection. InCVPR,2015. 7 [47] JiaxiangWu, CongLeng, YuhangWang, QinghaoHu, and
[34] Hyojin Park, Youngjoon Yoo, Geonseok Seo, Dongyoon Jian Cheng. Quantized convolutional neural networks for
Han, Sangdoo Yun, and Nojun Kwak. Concentrated- mobiledevices. CoRR,abs/1512.06473,2015. 2
comprehensive convolutions for lightweight semantic seg- [48] Tien-Ju Yang, Andrew G. Howard, Bo Chen, Xiao Zhang,
mentation. CoRR,abs/1812.04920,2018. 8 AlecGo, MarkSandler, VivienneSze, andHartwigAdam.
[35] HieuPham,MelodyY.Guan,BarretZoph,QuocV.Le,and Netadapt:Platform-awareneuralnetworkadaptationformo-
JeffDean. Efficientneuralarchitecturesearchviaparameter bileapplications. InECCV,2018. 2,3
sharing. CoRR,abs/1802.03268,2018. 2 [49] XiangyuZhang,XinyuZhou,MengxiaoLin,andJianSun.
[36] PrajitRamachandran,BarretZoph,andQuocV.Le. Search- Shufflenet: Anextremelyefficientconvolutionalneuralnet-
ingforactivationfunctions. CoRR,abs/1710.05941, 2017. workformobiledevices. CoRR,abs/1707.01083,2017. 2
2,4 [50] Hengshuang Zhao, Jianping Shi, Xiaojuan Qi, Xiaogang
[37] Mohammad Rastegari, Vicente Ordonez, Joseph Redmon, Wang, and Jiaya Jia. Pyramid scene parsing network. In
andAliFarhadi. Xnor-net:Imagenetclassificationusingbi- CVPR,2017. 7
naryconvolutionalneuralnetworks.CoRR,abs/1603.05279, [51] AojunZhou,AnbangYao,YiwenGuo,LinXu,andYurong
2016. 2 Chen. Incrementalnetworkquantization: Towardslossless
[38] OlgaRussakovsky,JiaDeng,HaoSu,JonathanKrause,San- cnns with low-precision weights. CoRR, abs/1702.03044,
jeevSatheesh,SeanMa,ZhihengHuang,AndrejKarpathy, 2017. 2

| Network       | Accuracy Madds | Params  | P-1  |
| ------------- | -------------- | ------- | ---- |
|               |                | (M) (M) | (ms) |
| large224/1.25 | 76.6           | 356 7.5 | 77.0 |
| large224/1.0  | 75.2           | 217 5.4 | 51.2 |
| large224/0.75 | 73.3           | 155 4.0 | 39.8 |
| large224/0.5  | 68.8           | 69 2.6  | 21.7 |
| large224/0.35 | 64.2           | 40 2.2  | 15.1 |
| large256/1.0  | 76.0           | 282 5.4 | 65.6 |
| large192/1.0  | 73.7           | 160 5.4 | 38.0 |
| large160/1.0  | 71.7           | 112 5.4 | 27.8 |
| large128/1.0  | 68.4           | 73 5.4  | 17.8 |
| large96/1.0   | 63.3           | 43 5.4  | 12.5 |
| small224/1.25 | 70.4           | 91 3.6  | 23.6 |
| small224/1.0  | 67.5           | 57 2.5  | 15.8 |
| small224/0.75 | 65.4           | 44 2.0  | 12.8 |
| small224/0.5  | 58.0           | 21 1.6  | 7.7  |
| small224/0.35 | 49.8           | 12 1.4  | 5.7  |
| small256/1.0  | 68.5           | 74 2.5  | 20.0 |
| small160/1.0  | 62.8           | 30 2.5  | 8.6  |
| small128/1.0  | 57.3           | 20 2.5  | 5.8  |
| small96/1.0   | 51.7           | 12 2.5  | 4.4  |
Table9.FloatingpointperformanceforLargeandSmallV3mod-
els.P-1correspondstolargesinglecoreperformanceonPixel1.
[52] ShuchangZhou,ZekunNi,XinyuZhou,HeWen,YuxinWu,
| andYuhengZou.                                   | Dorefa-net: Traininglowbitwidthconvo- |     |       |
| ----------------------------------------------- | ------------------------------------- | --- | ----- |
| lutionalneuralnetworkswithlowbitwidthgradients. |                                       |     | CoRR, |
| abs/1606.06160,2016.                            | 2                                     |     |       |
[53] BarretZophandQuocV.Le.Neuralarchitecturesearchwith
| reinforcementlearning. | CoRR,abs/1611.01578,2016. |     | 2,3 |
| ---------------------- | ------------------------- | --- | --- |
[54] BarretZoph,VijayVasudevan,JonathonShlens,andQuocV.
| Le. Learning   | transferable architectures | for scalable | image |
| -------------- | -------------------------- | ------------ | ----- |
| recognition.   | CoRR,abs/1707.07012,2017.  | 2            |       |
| A. Performance | table for different        | resolutions  |       |
andmultipliers
| We give detailed | table containing | multiply-adds, | accu- |
| ---------------- | ---------------- | -------------- | ----- |
racy,parametercountandlatencyinTable9.

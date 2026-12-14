PP-OCRv6: From 1.5M to 34.5M Parameters, Surpassing
Billion-Scale VLMs on OCR Tasks
YuboZhang,XueqingWang,ManhuiLin,YueZhang,PenglongyiDeng,
TingSun,TingquanGao,ZelunZhang,JiaxuanLiu,ChangdaZhou,
HongenLiu,SuyinLiang,ChengCui†,YiLiu,DianhaiYu,YanjunMa
PaddlePaddleTeam,BaiduInc.
†ProjectLeader
paddleocr@baidu.com
OfficialWebsite: https://www.paddleocr.com
SourceCode: https://github.com/PaddlePaddle/PaddleOCR
Models: https://huggingface.co/PaddlePaddle
Abstract
Vision-LanguageModels(VLMs)haveachievedimpressiveresultsongeneralvision-language
tasks,yettheysufferfromhallucination,impreciselocalization,andprohibitivecomputational
costwhenappliedtodedicatedOCRscenarios. ThispaperpresentsPP-OCRv6,alightweight
OCRsystemthatcombinesarchitecturalinnovationwithdata-centricoptimization. PP-OCRv6
redesignsthebackbone,detectionneck,andrecognitionneckaroundaunifiedMetaFormer-
stylebuildingblockwithstructuralreparameterization,decouplingspatialtokenmixingfrom
channelmixingandsupportingbothtasksthroughtask-specificstrideconfigurations. Three
model tiers (medium, small, tiny) share the same block primitives, covering deployment
scenarios from server to edge. On our in-house benchmarks, PP-OCRv6_medium achieves
83.2%recognitionaccuracyand86.2%detectionHmean,outperformingPP-OCRv5_serverby
+5.1%and+4.6%respectivelywhilesurpassingQwen3-VL-235B,GPT-5.5,andGemini-3.1-Pro
withordersofmagnitudefewerparameters. Thetinytierachieves3.9×fasterinferencethan
PP-OCRv5_mobileonIntelXeonCPUwhilemaintainingcomparableaccuracy.
Figure1 | PerformancecomparisonbetweenPP-OCRv6,PP-OCRv5,andVision-Language
Models. Left: textdetectionaverageHmean(%)onourin-housebenchmark. Right: text
recognitionweightedaverageaccuracy(%)ontherecognitionbenchmark.
6202
nuJ
11
]VC.sc[
1v80131.6062:viXra

1. Introduction
The field of computer vision is increasingly dominated by large-scale models, particularly
Vision-LanguageModels(VLMs),whichhavedemonstratedimpressivegeneralistcapabilities
acrossawiderangeoftasks[1,2]. Thistrendofscalingmodelsizehasnaturallyextendedto
OCR,withmodernVLM-basedapproachespromisinganend-to-endsolutionforextractingtext
fromcomplex,real-worldimages. Whiletheperformanceoftheselargemodelsisacademically
remarkable,theprevailingfocusonscaleoftenencounterssignificantpracticallimitationswhen
deployedinreal-worldOCRscenarios,whichdemandnotonlyhighrecognitionaccuracybut
alsoprecision,reliability,andefficiency.
A primary challenge arises from the ”generalist’s dilemma.” Unified VLM architectures,
although designed for diverse tasks, often lack the specialized capabilities needed for high-
precision OCR. This manifests in three critical limitations: (1) Imprecise Localization: These
modelsoftenfailtoproducethetight,accurateboundingboxesessentialfordocumentanalysis.
(2) Hallucination: In complex layouts, models can confidently generate plausible yet incor-
recttext,presentingacriticalvulnerabilityfordata-sensitiveapplications. (3)Computational
Inefficiency: Massive parameter counts render these models impractical for deployment in
resource-constrainedenvironmentsorforservicesdemandinghigh-throughput,low-latency
processing.
Thesechallengesnaturallysteerthefocusbacktowardslightweight,specializedOCRsys-
tems. PaddleOCR[3]hasestablishedastrongtrackrecordinthisdirection,evolvingthrough
PP-OCRv2[4],PP-OCRv3[5],PP-OCRv4,andPP-OCRv5[6]. ThePP-OCRserieshasexplored
two complementary directions for improving accuracy. On the architecture side, PP-OCRv3
introducedSVTR-LCNetandLK-PAN,whilePP-OCRv4adoptedPPHGNetV2andLCNetV3as
serverandmobilebackbonesrespectively. Onthedataside,PP-OCRv5inheritedthePP-OCRv4
architectureandfocusedonsystematicdatacurationalongthreedimensions: difficulty,accuracy,
anddiversity. PP-OCRv5demonstratedthatwithsufficienthigh-qualitydata,theperformance
ceilingofa5M-parametermodelisfarhigherthancommonlyassumed.
Inthiswork,wepresentPP-OCRv6,whichcombinesbothdirections. WhileinheritingPP-
OCRv5’sprovendatacurationmethodology,PP-OCRv6introducesafundamentallyredesigned
modelarchitecture. Weobservethatunderthesamedataregime,theexistingbackbonedesigns
(HGNetV2forserver,LCNetV3formobile)havereachedtheirstructuralcapacity. Specifically,
the MobileNet-style DW→SE→PW block in LCNetV3 does not exploit modern lightweight
design principles such as the MetaFormer paradigm [7, 8]; the dense 9×9 convolutions in
LKPANcanbereplacedbyefficientreparameterizablealternativeswithequivalentreceptive
fields;andthedual-architectureapproach(separatebackbonefamiliesforserverandmobile)
increasesengineeringcomplexityunnecessarily.
Ourmaincontributionsaresummarizedasfollows:
1. Unified and Scalable Model Family: We deliver a comprehensive, three-tier OCR model
family spanning 1.5M to 34.5M parameters. The medium-tier model achieves an 86.2%
detectionH-meanand83.2%recognitionaccuracy,servingasahighlyefficient,production-
readyinfrastructureforbothindustrialdeploymentandlarge-scaledatapipelines.
2. TailoredLightweightArchitecturalInnovations: Weintroduceasuiteoflightweightarchi-
tecturalcomponentscustom-designedforOCRtasks. Specifically,wepropose: (i)LCNetV4,
aMetaFormer-stylelightweightbackboneintegratedwithstructuralreparameterization;(ii)
RepLKFPN(ReparameterizableLarge-KernelFeaturePyramidNetwork),adetectionneck
leveragingdilatedreparameterizabledepthwiseconvolutionsforlarge-scalereceptivefields;
2

Figure2 | OverviewofthePP-OCRv6system. Thepipelineconsistsoftextdetectionandtext
recognition,bothbuiltontheunifiedLCNetV4backbone. Threemodelvariants(medium,
small,tiny)sharethesameblockprimitiveswithdifferentdepth/widthconfigurations.
and(iii)EncoderWithLightSVTR,arecognitionneckpoweredbylocal-globalattentionand
additiveskipconnections.
3. Extensive Multi-Language and Scenario Generalization: We scale the unified model to
support50languagesandawiderangeofchallengingindustrialscenes(e.g.,digitaldisplays,
dot-matrix characters, and tire prints). This significantly enhances OCR performance in
specializedscenariosthataretraditionallyunderservedbygeneral-purposevisual-language
models.
Theseresultsprovidecompellingevidencethatlightweight,specializedOCRsystems—when
equippedwithmodernarchitecturedesignsandhigh-qualitytrainingdata—offerapractical
andeffectivealternativeforproductionOCRdeploymentinthelarge-modelera.
2. Improvement Strategies
ThissectionpresentsthekeytechnicalimprovementsinPP-OCRv6. WefirstdescribeLCNetV4,
theunifiedbackbone(Section2.1),thendetaildetection-specific(Section2.2)andrecognition-
specific(Section2.3)improvements.
2.1. LCNetV4: MetaFormer-StyleLightweightBackbone
PP-OCRv5 employs two separate backbone families: PPHGNetV2 for the server model and
LCNetV3[9]forthemobilemodel. Thisdual-architecturedesignincreasesengineeringcom-
plexityintraining,deployment,andmaintenance. LCNetV3followstheMobileNet-style[10]
conventioninwhichdepthwiseconvolution,squeeze-and-excitation,andpointwiseconvolution
arestackedsequentiallywithoutexplicitfunctionaldecomposition. Thisdesignconflatesspatial
aggregationandcross-channelinteractionintoasinglemonolithicblock,limitingtheflexibility
tooptimizeeachoperationindependently.
TheMetaFormer[7]frameworkoffersanalternativeperspective: aneffectivearchitecturecan
bedecomposedintoatokenmixerforspatialfeatureaggregationandachannelmixerforper-
positionfeaturetransformation. RepViT[8]validatedthisdecompositiononlightweightCNNs,
showingconsistentaccuracygainsoverMobileNet-stylebaselinesatcomparablecomputational
budgets.
Building on these findings, we design LCNetV4 around an explicit token mixer / chan-
nel mixer decomposition, augmented with structural reparameterization [11] to enrich the
3

Figure3 | LCNetV4backbonearchitecture. Left: blockcomparisonbetweenLCNetV3Blockand
LCNetV4Block,alongwithRepDWConvdetail. Right: LCNetV4inrecognitionmodeand
detectionmode.
training-timerepresentationalcapacitywithoutincreasinginferencecost. AsingleLCNetV4
implementation serves both text detection and text recognition through task-specific stride
configurations(Figure3),unifyingthepreviouslyseparatebackbonefamiliesintoonecodebase.
2.1.1. LCNetV4Block
FollowingtheMetaFormerparadigm,theLCNetV4Block(Figure3)decomposeseachlayerinto
atokenmixerfollowedbyachannelmixer. Letx ∈ R𝐶×𝐻×𝑊 denotetheinputfeature. Theblock
computes:
(cid:0) (cid:1)
xˆ =SE DW(x) +x (1)
y =𝑊 𝜎(𝑊 xˆ)+xˆ (2)
2 1
whereDW(·) isa3×3depthwiseconvolution(thetokenmixer),SEisanoptionalsqueeze-and-
excitation[12]module,𝑊 ∈ R2𝐶×𝐶 and𝑊 ∈ R𝐶×2𝐶 are1×1pointwiseconvolutionsforming
1 2
thechannelmixerwithexpansionratio2,and𝜎isGELU.Bothstagesemployidentityshortcuts
whenthespatialresolutionandchanneldimensionremainunchanged.
Thisseparationhastwopracticaladvantages. First,itprovidesindependentdesignknobs:
the token mixer controls the spatial receptive field while the channel mixer controls the per-
4

DesignAspect LCNetV3 LCNetV4(Ours)
ArchitectureParadigm MobileNet-style MetaFormer
(DW→SE→PW) (TokenMixer+ChannelMixer)
ChannelInteraction Single1×1PWConv Expand(2×)→Act→Compress
+residualconnection
SpatialMixing PlainDWConv RepDWConv(3-branch)
(3×3+1×1+identity)
BNInitialization Standard Zero-initoncompressBN
ScalingStrategy Uniformscalefactor Per-tierdepth/widthconfig
Table1 | BlockdesigncomparisonbetweenLCNetV3andLCNetV4.
position representational capacity, and the two can be tuned without mutual interference.
Second,itenablestargetedapplicationofstructuralreparameterizationtothetokenmixeralone,
asdiscussedbelow.
Reparameterization of the token mixer. The token mixer in Eq. (1) performs depthwise
convolution followed by a residual addition. As shown by RepVGG [11], any convolution
withanidentityshortcutcanbeaugmentedwithadditionalparallelbranchesduringtraining
and then merged into a single convolution at inference via algebraic equivalence. We apply
this insight to the depthwise layer: during training, we maintain a 3×3 DW branch, a 1×1
DW branch, and a batch-normalized identity branch, all summed before a shared BN layer.
At inference, the three branches are fused into one 3×3 DW convolution by zero-padding
the 1×1 kernel and the identity to 3×3, then summing the weight tensors. This introduces
zeroadditionalinferencecostwhileprovidingaricheroptimizationlandscapeduringtraining
throughtheimplicitensembleofdifferent-scalereceptivefields.
Wedonotapplyreparameterizationtothechannelmixerbecause1×1convolutionsalready
operatewithmaximalparameterefficiencyperFLOP(everyparametercontributesaunique
cross-channelinteraction)andlackspatialextent,somulti-branchaugmentationoffersnegligible
benefit. Thisasymmetricuseofreparameterization,applyingittothespatialDWlayerbutnot
the1×1layers,followsthesamedesignprincipleasRepViT[8].
ComparisonwithLCNetV3. Table1summarizesthearchitecturaldifferences. Theoriginal
MobileNetV3blockinLCNetV3placesthe1×1expansionbeforetheDWconvolution,coupling
token mixing and channel mixing into an inseparable sequence. By contrast, LCNetV4Block
movestheDWconvolutiontothefrontandappliesthe1×1expand-compresspairasastan-
daloneresidualchannelmixer. Thisenablesboththeuseofstructuralreparameterizationonthe
DWlayerandtheBNzero-initializationonthecompresslayer(whichmakeseachblockbehave
asidentityatthestartoftraining,stabilizingconvergencefordeeperconfigurations).
2.1.2. NetworkArchitectureandScaling
LCNetV4isdesignedtoservebothtextdetectionandtextrecognitionwithinasinglecodebase,
differentiatedonlybystrideconfigurationandoutputinterface. UnlikeLCNetV3,whichapplies
auniformscalefactortoresizeallchannelssimultaneously,LCNetV4adoptsexplicitper-tier
configurationswithindependentlytuneddepthandwidthateachstage(Table2).
The two task modes differ in their spatial processing strategy. In detection mode, each
5

| Task Tier | Stem        | Stage1 | Stage2 | Stage3 | Stage4 |
| --------- | ----------- | ------ | ------ | ------ | ------ |
|           |             | 2×16   | 3×32   | 5×64   | 3×160  |
| Tiny      | Branch(16)  |        |        |        |        |
| Det Small | Branch(48)  | 2×48   | 3×96   | 5×192  | 3×384  |
| Medium    | Branch(128) | 2×128  | 3×256  | 5×512  | 3×896  |
| Tiny      | Simple(48)  | 1×48   | 1×48   | 3×96   | 4×160  |
| Rec Small | Branch(96)  | 1×96   | 2×96   | 7×192  | 3×384  |
|           |             | 1×128  | 3×256  | 7×512  | 3×768  |
| Medium    | Branch(128) |        |        |        |        |
Fullmodelparameters(Det/Rec)
| Tiny   | 0.43M/1.1M | (end-to-end: | 1.5M)  |     |     |
| ------ | ---------- | ------------ | ------ | --- | --- |
| Small  | 2.48M/5.2M | (end-to-end: | 7.7M)  |     |     |
| Medium | 15.5M/19M  | (end-to-end: | 34.5M) |     |     |
Table2 | LCNetV4networkconfigurationsfordetectionandrecognition. Depth: numberof
LCNetV4Blocksperstage. Width: channeldimension. Recognitionmodeusesasymmetric
(2,1)
stride inStage3–4topreservewidth. Paramsdenotesfullmodelparameters(backbone+
neck+head).
stagetransitionappliesstandardstride-2downsampling,producingmulti-scalefeaturemapsat
strides4,8,16,and32forFPN-basedprocessing. Inrecognitionmode,thewidthdimensionmust
bepreservedforsequentialCTC/NRTRdecoding. Weaddressthisbyapplyingasymmetric
stride (2,1) attheStage3andStage4transitions,whichhalvestheheightateachstepwhile
leavingthewidthintact. AfterStage4,averagepoolingalongtheheightaxisproducesa1-D
[𝐵,𝐶,1,𝑊].
featuresequenceofshape Thisasymmetricstridemechanismiswhatallowsasingle
backbonetooutputboth2-Dspatialpyramids(fordetection)and1-Dsequentialfeatures(for
recognition). Table2summarizestheper-tierconfigurationsforbothtasks;Figure3illustrates
bothmodes.
2.2. TextDetection
InPP-OCRv6,weadoptLCNetV4asthebackbonenetworkforthetextdetectionmodel. Ontop
ofthenewbackbone,weapplythreeadditionalstrategiestofurtherimprovedetectionaccuracy
whilemaintainingefficiency: (1)RepLKFPN,alightweightfeaturepyramidwithlargereceptive
field;(2)AuxiliaryDeepSupervisionforbetterintermediatefeaturelearning;(3)introducing
FocalLoss[13]combinedwithDiceLoss[14]forper-pixelsupervision.
2.2.1. RepLKFPN:LightweightLarge-KernelFeaturePyramid
Thefeaturepyramidnetwork(FPN)playsacriticalroleinfusingmulti-scalefeaturesfortextde-
tection. InPP-OCRv5_mobile_det,RSEFPNusesstandard3×3convolutionswithSqueeze-and-
Excitation(SE)attention[12]astheoutputconvolutionblockateachpyramidlevel. However,
thesestandardconvolutionsareparameter-heavy,whileeachblockonlyprovidesalocal3×3
receptivefield.
RepLKFPNkeepstheoveralltop-downFPNfusionstructureunchangedandreplacesonly
thisper-levelrefinementblockwithadepthwise-separabledesign: aDilatedReparamBlock[15]
followedbya1×1pointwiseconvolutionandSEattention. Inourimplementation,theDilat-
7×7
edReparamBlock uses a depthwise convolution as the main branch, plus three parallel
dilateddepthwisebranches(5×5withdilation1,3×3withdilation2,and3×3withdilation3).
Thesebranchesenrichtheper-levelrefinementblockwithmulti-scalespatialpatternsduring
6

Figure4 | PP-OCRv6textdetectionarchitecture. Top: overallpipelinewithLCNetV4backbone,
RepLKFPNneck,DBhead,andtraining-onlyauxiliaryDBheads. Bottom: RepLKFPNperforms
top-downmulti-scalefusionandlarge-kernelper-levelrefinementbeforeaggregatingoutputs
at1/4resolution.
training. At inference, all branches are merged into a single 7×7 depthwise convolution via
structuralreparameterization[11],incurringnoadditionalbranchlatency. Table3comparesthe
parametercountofthewholeFPNneckandthelocalreceptivefieldoftheper-levelrefinement
block.
| Module          | Params Per-levelrefinementblock | BlockRF |
| --------------- | ------------------------------- | ------- |
| RSEFPN          | 172K 3×3Conv                    | 3×3     |
| RepLKFPN(train) | 140K DilatedReparamBlock        | 7×7     |
| RepLKFPN(infer) | 118K 7×7DWConv                  | 7×7     |
Table3 | ParametercomparisonofthewholeFPNneck(out_channels=96). TheRFcolumn
denotesthelocalreceptivefieldoftheper-levelrefinementblock.
ThisdesignreducesthewholeFPNneckparametersfrom172Kto118Kafterreparameter-
ization,whileincreasingthelocalRFoftheper-levelrefinementblockfrom3×3to7×7. This
providesstrongerlocalcontextmodelingforfusedpyramidfeaturesandbenefitsthedetection
ofbothlargeanddensely-arrangedtext.
7

2.2.2. AuxiliaryDeepSupervision
In PP-OCRv5_mobile_det, supervision is only applied to the final fused feature map, which
meansgradientsignalsmustpropagatethroughtheentireFPNbeforereachingthebackbone.
Thiscanleadtoinsufficientlearningofintermediatefeatures,particularlyatdeeperscales.
Weintroduceauxiliarypredictionheads[16]atthreeFPNlevels(P2,P3,P4). Eachauxiliary
headindependentlypredictstheshrinkmap,thresholdmap,andbinarymapusingthesame
headarchitectureasthemainbranch. Duringtraining,theauxiliaryoutputsaresupervisedwith
thesamelossformulationasthemainbranch(Dice+Focallossontheshrinkmapandbinary
map, L1 loss on the threshold map), weighted by per-scale coefficients (𝜆 = 0.4, 𝜆 = 0.3,
P2 P3
𝜆 =0.2). Thisdeepsupervisionprovidesstrongergradientsignalstointermediatefeatures
P4
andactsasaregularizer. Atinference,theauxiliaryheadsareremoved,sothemodelsizeand
speedremainunchanged.
2.2.3. FocalLossforPer-PixelSupervision
PP-OCRv5_mobile_detusesonlyDiceLoss[14]fortheprobabilitymapsupervision. DiceLossis
aset-levelmetricthatcomputesasinglescalarmeasuringtheglobaloverlapbetweenprediction
andgroundtruth—itprovideslessexplicitpixel-wisediscriminationbetweeneasyandhard
samples. Although OHEM [17] is applied, it relies on per-pixel loss ranking to select hard
negatives,whichmaylimittheeffectivenessofhard-sampleminingbecausetheoptimization
objectiveisdominatedbyglobalregionoverlap..
Toaddressthis,weintroduceFocalLoss[13]asanexplicitper-pixelsupervisionsignaland
combineitwithDiceLoss:
L =𝜆 ·L +𝜆 ·L (3)
shrink dice Dice focal Focal
where 𝜆 = 𝜆 = 1.0. Focal Loss computes an independent loss value for each pixel via
dice focal
−𝛼 𝑡 (1− 𝑝 𝑡 )𝛾 log(𝑝 𝑡 ),providingtrueper-pixelsupervisionthatDiceLossalonecannotoffer. We
set𝛼 =0.25and𝛾 =2.5. Thetwolossesarecomplementary: DiceLossoptimizesglobalregion
overlap,whileFocalLossprovidesfine-grainedper-pixelgradientsthatadaptivelyemphasize
hardexamples,enablingmorepreciselearningatthepixellevel.
2.3. TextRecognition
The PP-OCRv6 recognition system (Figure 5) adopts a Backbone–Neck–Head pipeline. The
LCNetV4backboneencodestheinputtextlineimage(3×48×𝑊)intoacompactfeaturemap
F ∈ R𝐵×𝐶×1×𝑊 , where the height has been collapsed to 1 by the asymmetric stride design
described above. This feature map is then passed to the EncoderWithLightSVTR neck (for
medium/smallmodels)ordirectlyreshaped(fortiny),beforebeingdecodedbyamulti-head
architecturecombiningCTC[18]andNRTR[19]. Atinference,onlytheCTCbranchisevaluated
for parallel decoding; the NRTR branch participates only during training, functioning as an
implicitlanguagemodelthatregularizesthesharedencoderrepresentationsthroughauxiliary
cross-entropysupervisionwithlabelsmoothing.
2.3.1. EncoderWithLightSVTR
The recognition neck in PP-OCRv5 (EncoderWithSVTR) applies global self-attention to the
featuresequenceandthenfusestheresultwiththeinputviaconcatenationalongthechannel
axis,followedbya1×1projectionfrom2𝐶 backto𝐶. Thisconcatenation-basedskipdemandsa
8

Figure5 | PP-OCRv6textrecognitionarchitecture. Top: overallrecognitionpipelinewhereinput
passesthroughLCNetV4backbone,thenLightSVTRneck(medium/small)orReshape+FC
(tiny),feedingintoCTCHeadforinferenceandNRTRHeadfortraining. Bottom: comparison
betweenEncoderWithLightSVTRandEncoderWithSVTR.
2𝐶×𝐶 projectionmatrix,whichisparameter-heavy(e.g.,2×120×120 =28,800parametersfor
themobilemodel)andprovideslimitedinductivebiasaboutthelocalstructureoftext.
WeproposeEncoderWithLightSVTR(Figure5)toaddressbothissuessimultaneously. The
design rests on two observations: (1) text is inherently sequential, so local context along the
horizontalaxisiscomplementarytoglobalattention;(2)additiveskipconnectionsaresufficient
forfeaturefusionwhendimensionsmatch,avoidingthedoubledchannelwidth.
Concretely, the input feature map F is first projected by a 1×1 convolution to reduce the
channeldimensionfrom𝐶 toasmaller 𝐷(e.g., 𝐷=192formedium). Adepthwiseconvolution
withkernel1×7isthenappliedalongthewidthaxis,injectinglocalpositionalawarenessof
neighboringcharactersbeforeanyglobalinteractionoccurs. Thislocal-context-firstdesignis
motivatedbytheobservationthatcharacterboundariesandinter-characterspacingarehighly
informativeforrecognition,yetpurelyglobalattentiontreatsallpositionsequally. Thelocally-
primedfeaturesthenpassthrough 𝐿stackedTransformerblocks(MHSA+FFN).Finally,the
outputisaddedelement-wisetoalightweight1×1skipprojectionoftheoriginalinput:
y =Tr (cid:32)(cid:32)(cid:32) a (cid:32)(cid:32)(cid:32)(cid:32) n (cid:32)(cid:32)(cid:32)(cid:32) s (cid:32)(cid:32) f (cid:32)(cid:32)(cid:32) o (cid:32)(cid:32)(cid:32)(cid:32) r (cid:32)(cid:32) m (cid:32)(cid:32)(cid:32)(cid:32)(cid:32)(cid:32) e (cid:32)(cid:32)(cid:32)(cid:32) r (cid:32)(cid:32) B (cid:32)(cid:32)(cid:32)(cid:32)(cid:32) l (cid:32)(cid:32) o (cid:32)(cid:32)(cid:32) c (cid:32)(cid:32)(cid:32)(cid:32) k (cid:32)(cid:32)(cid:32)(cid:32) 𝐿 (cid:32)(cid:32) (cid:0) (cid:32)(cid:32) D (cid:32)(cid:32)(cid:32)(cid:32)(cid:32) W (cid:32) C (cid:32)(cid:32)(cid:32) o (cid:32)(cid:32)(cid:32)(cid:32) n (cid:32)(cid:32)(cid:32)(cid:32) v (cid:32)(cid:32)(cid:32)(cid:32)1(cid:32)(cid:32) × (cid:32)(cid:32)(cid:32)(cid:32)7(cid:32)(cid:32)(cid:32) ( (cid:32)(cid:32)(cid:32) C (cid:32)(cid:32)(cid:32)(cid:32)(cid:32) o (cid:32)(cid:32)(cid:32) n (cid:32)(cid:32)(cid:32)(cid:32) v (cid:32)(cid:32)(cid:32)(cid:32)1(cid:32)(cid:32)(cid:32) × (cid:32)(cid:32)(cid:32)1(cid:32)(cid:32)(cid:32)(cid:32) ( (cid:32)(cid:32) x (cid:32)(cid:32)(cid:32)(cid:32) ) (cid:32)(cid:32) ) (cid:32) (cid:1) +C (cid:32) o (cid:32)(cid:32)(cid:32)(cid:32) n (cid:32)(cid:32)(cid:32)(cid:32) v s 1 k × i (cid:32)1(cid:32) p (cid:32)(cid:32)(cid:32) ( (cid:32)(cid:32)(cid:32) x (cid:32) ) (4)
(cid:124) (cid:123)(cid:122) (cid:125) (cid:124) (cid:123)(cid:122) (cid:125)
local-globalpath skippath
Theadditivefusioncostsonly𝐶×𝐷parameters(vs. 2𝐶2 forconcatenation),andtheDWConv
addsmerely 𝐷×7depthwiseparameters—negligibleoverhead. Forthemediummodelweset
𝐷=192, 𝐿=2,MLPratio4.0;forsmall, 𝐷=120, 𝐿=2,ratio2.0.
2.3.2. TinyModel: MinimalistDesign
The tiny recognition model (1.1M params) forgoes the encoder neck entirely. The backbone
output (
R𝐵×160×1×𝑊
) is directly reshaped and projected to 80 dimensions via a learned linear
layer, then fed into the CTC/NRTR decoder heads. To compensate for the reduced model
9

capacity, we employ knowledge distillation from the medium model. Since the tiny model
uses a smaller character dictionary (to reduce output layer size and improve efficiency), we
first train a dedicated medium teacher model with the same dictionary as the tiny student,
ensuringvocabulary-consistentlogitalignment. Theteacheristhenfrozenduringdistillation.
Thetrainingobjectiveis:
L =LGT +LGT +𝜆·LCTC (5)
tiny CTC NRTR KL
where LGT and LGT arestandardground-truthsupervisionlossesfortheCTCandNRTR
CTC NRTR
branchesrespectively,andLCTC isaKL-divergencelossthatalignsthestudent’sCTCoutput
KL
probabilitydistributionwiththeteacher’s:
𝑇
LCTC = 1 ∑︁ 𝐷 (cid:0)𝑝teacher ∥ 𝑝student(cid:1) (6)
KL 𝑇 KL 𝑡 𝑡
𝑡=1
where 𝑝 𝑡 denotestheper-timestepsoftmaxdistributionoverthevocabulary. Becauseteacher
andstudentsharetheidenticaldictionary,theCTClogitscanbedirectlyalignedwithoutany
projectionorvocabularymapping. TheNRTRbranch,supervisedonlybygroundtruthwith
labelsmoothing,actsasanauxiliaryregularizerduringtrainingandisdiscardedatinference.
Weset 𝜆=1.0inallexperiments.
3. Experiments
3.1. ExperimentalSetup
Training Configuration. All models are implemented in PaddlePaddle and trained with
Adamoptimizer(𝛽 =0.9, 𝛽 =0.999)usingcosinelearningrateschedulewithlinearwarmup.
1 2
Recognition models are trained for 100 epochs with L2 regularization (3×10−5). Detection
modelsaretrainedfor500epochswithL2regularization(1×10−6). Multi-scaletrainingwith
inputsizes [320×32,320×48,320×64] isusedforrecognition. Detectionuses640×640input
withCopyPasteaugmentation.
Data. PP-OCRv6inheritsthedata-centricmethodologyfromPP-OCRv5[6],trainingonthe
curatedlarge-scaledatasetconstructedthroughprincipleddifficultyfiltering(confidence0.95–
0.97 sweet spot), accuracy verification, and diversity sampling (1000 K-means clusters). To
support the expanded scenario coverage, we further augment the training data with both
syntheticgenerationandreal-worldcollectiontargetingindustrialscenessuchasdigitaldisplays,
dot-matrixcharacters,tireparameters,andpoweradaptertext. Thisshareddatafoundation
enablesfairablationofthearchitectureimprovements.
3.2. TextDetection
3.2.1. MainResults
Table4comparesdetectionHmeanonourin-housebenchmarkcovering16categoriesacross
PP-OCRv6, PP-OCRv5, andstate-of-the-artVLMs. Detailedablationstudiesvalidatingeach
individualstrategyareprovidedinAppendixC.2.
PP-OCRv6consistentlyimprovestextdetectionaccuracyoverpreviousPP-OCRmodels. PP-
OCRv6_mediumachievesthebestaverageHmeanof86.2%,outperformingPP-OCRv5_server
10

Scenario-specificHmean(%)
Model AVG
Handwritten Printed
TC Anc. JP Blur Emo. Warp Pin. Art. Tab. Rot. Indus. Gen.
CN EN CN EN
Vision-LanguageModels
Gemini-3.1-Pro 46.8 53.4 56.5 47.3 47.6 39.0 45.8 38.2 50.0 68.1 44.6 40.6 65.2 26.9 22.1 52.5 50.2
GPT-5.5 45.6 42.4 58.5 50.2 51.9 35.0 26.7 42.0 49.1 97.5 37.7 36.3 52.0 71.0 10.0 36.2 32.6
Qwen3-VL-235B 38.3 56.5 66.0 41.7 37.0 19.3 13.1 27.0 38.5 81.2 28.5 33.0 68.3 19.6 2.1 48.4 32.3
Kimi-K2.6 12.8 12.5 25.5 10.1 18.5 8.2 7.5 11.2 16.9 28.9 13.9 6.8 16.1 10.9 0.8 6.3 10.9
MiniMax-M3 12.0 13.7 19.3 9.8 14.1 7.7 11.1 10.6 16.1 32.8 12.8 8.5 16.6 5.5 0.1 6.4 6.4
PP-OCRv5
PP-OCRv5_server 81.6 80.3 84.1 94.5 91.7 81.5 67.6 77.2 90.1 96.2 87.6 67.1 67.3 97.1 80.0 64.3 79.7
PP-OCRv5_mobile 75.2 74.4 77.7 90.5 91.0 82.3 58.1 72.7 87.4 93.6 82.7 57.5 52.5 92.8 64.7 52.8 72.1
PP-OCRv6(Ours)
PP-OCRv6_medium 86.2 83.7 84.0 95.1 93.7 86.3 80.2 84.3 94.1 99.6 88.6 74.0 69.0 96.8 93.8 73.3 82.8
PP-OCRv6_small 84.1 80.5 87.1 94.2 93.6 85.7 72.6 82.3 92.6 99.7 87.6 69.6 65.3 95.6 93.7 67.6 78.2
PP-OCRv6_tiny 80.6 79.4 85.9 93.1 92.3 83.7 63.0 76.6 89.3 99.8 86.1 59.0 60.1 94.7 91.0 62.0 73.8
Table4 | TextdetectionHmean(%)onourin-housebenchmark(16categories). Red and blue
cellsindicatethebestandsecond-bestresultspercolumn,respectively.
Abbreviations:CN:Chinese,EN:English,TC:TraditionalChinese,Anc.:AncientText,JP:Japanese,Emo.:Emoji,
Pin.:Pinyin,Art.:ArtisticText,Tab.:TableOCR,Rot.:Rotate,Indus.:IndustrialCharacters,Gen.:GeneralScenes.
by4.6percentagepoints,withnotablegainsonJapanese,ancienttext,rotatedtext,andindustrial-
characterscenarios. PP-OCRv6_smallfurtherreaches84.1%averageHmeanandalsosurpasses
PP-OCRv5_server,whilePP-OCRv6_tinyobtains80.6%averageHmean,approachingtheserver
baselineandclearlyoutperformingPP-OCRv5_mobile.
ComparedwithVLMs,thePP-OCRv6detectionmodelsshowasubstantialadvantagein
precise text localization. PP-OCRv6_medium exceeds the best VLM result, Gemini-3.1-Pro,
by39.4percentagepoints(86.2%vs. 46.8%),andevenPP-OCRv6_tinyoutperformsitby33.8
percentage points (80.6% vs. 46.8%). Qwen3-VL-235B, Kimi-K2.6, and MiniMax-M3 achieve
averageHmeanscoresofonly38.3%,12.8%,and12.0%,respectively. Theconsistentgapacross
all evaluated VLMs suggests that accurate text localization remains challenging for current
general-purposeVLMsandcontinuestobenefitfromspecializedOCRarchitectures.
3.2.2. RobustnesstoInputResolutionVariation
Toevaluatedetectionrobustnessunderinput-resolutionperturbations,weconstructascaled
validationbenchmarkbyrandomlysampling600imagesfromthedetectionvalidationsetand
resizingeachimageusingsevenscalefactorsrangingfrom0.35×to2.83×. Thesc√alesforma
symmetric geometric progression around the original resolution, with a ratio of 2 between
adjacentlevels,providingapproximatelyuniformsamplinginscalespacewhilecoveringboth
moderate and substantial resolution variations. Polygon annotations are scaled by the same
factor as the image and validated before evaluation. We report Hmean at each tested scale,
togetherwiththemeanHmean,standarddeviation,andcoefficientofvariation(CV)acrossall
scales.
Table 5 shows that PP-OCRv6 is consistently more robust to resolution variation. PP-
OCRv6_mediumobtainsboththehighestmeanHmean(86.67%)andthelowestCV(5.19%),
whilePP-OCRv6_smallandPP-OCRv6_tinyalsoachievelowerCVthanthePP-OCRv5baselines.
Attheextreme2.83×scale,allPP-OCRv6modelsretainover81%Hmean,clearlyoutperforming
PP-OCRv5_server(67.28%)andPP-OCRv5_mobile(65.81%).
11

Model 0.35× 0.50× 0.71× 1.00× 1.41× 2.00× 2.83× Mean↑ Std.↓ CV↓(%)
PP-OCRv4_server 55.76 69.75 71.32 73.30 73.42 68.39 57.09 67.00 6.91 10.31
PP-OCRv4_mobile 48.53 65.51 68.38 68.56 69.73 68.56 64.65 64.84 6.87 10.60
PP-OCRv5_server 74.70 82.37 86.30 85.88 84.17 79.13 67.28 79.98 6.41 8.02
PP-OCRv5_mobile 66.94 73.59 79.20 81.50 80.77 75.39 65.81 74.74 5.91 7.90
PP-OCRv6_medium 76.29 85.00 89.04 89.72 89.69 89.04 87.94 86.67 4.50 5.19
PP-OCRv6_small 71.86 81.12 86.35 88.52 88.65 87.75 86.52 84.40 5.64 6.68
PP-OCRv6_tiny 69.21 78.12 83.64 84.74 84.92 84.24 81.81 80.95 5.27 6.52
Table5 | Resolutionrobustnessoftextdetectionmodels. HmeanandMeanarehigher-is-better,
whileStd. ↓andCV↓arelower-is-better. Red and blue cellsindicatethebestandsecond-best
resultspercolumn,respectively.
3.3. TextRecognition
3.3.1. MainResults
Table6comparesrecognitionaccuracyonourin-housebenchmark(15categories)acrossPP-
OCRv6,PP-OCRv5,andstate-of-the-artVLMs.
Scenario-specificAccuracy(%)
Model W-Avg
Handwritten Printed
TC Anc. JP Conf. Spec. Gen. Pin. Art. Indus. Screen Card
CN EN CN EN
Vision-LanguageModels
GPT-5.5 64.2 19.2 56.9 75.7 82.2 57.5 63.7 58.6 49.1 48.3 67.7 50.4 53.0 62.4 67.7 71.1
Qwen3-VL-235B 74.9 49.7 73.2 82.3 86.2 76.4 33.6 66.2 56.1 49.0 82.5 76.5 69.6 74.7 73.8 78.7
Kimi-K2.6 62.9 31.0 58.4 76.8 80.9 62.7 16.5 54.1 43.5 38.0 68.0 45.2 59.9 57.1 58.4 68.4
MiniMax-M3 54.1 15.5 60.3 63.5 81.5 53.2 2.2 43.7 42.2 42.8 53.8 50.3 44.3 44.1 56.6 67.0
Gemini-3.1-Pro 71.4 46.4 73.0 80.0 90.5 69.5 18.0 67.2 54.4 50.3 74.6 75.9 63.1 69.1 73.2 75.9
PP-OCRv5Series
PP-OCRv5_server 78.1 58.0 59.6 90.1 85.1 74.7 60.4 73.7 59.4 56.8 86.5 74.4 64.0 70.2 68.1 87.6
PP-OCRv5_mobile 73.7 41.7 50.9 86.0 86.0 72.0 57.8 75.8 55.7 54.8 80.7 72.5 54.0 59.3 57.6 81.7
PP-OCRv6(Ours)
PP-OCRv6_medium 83.2 62.1 67.8 91.5 94.1 78.6 72.4 90.5 64.9 61.7 87.5 78.1 71.2 77.4 82.5 88.1
PP-OCRv6_small 81.3 57.6 61.1 90.5 93.3 77.0 71.1 88.2 64.1 60.2 85.7 75.9 68.4 76.4 79.7 86.9
PP-OCRv6_tiny 73.5 40.1 39.3 86.7 88.4 65.0 68.4 89.8 52.3 57.1 78.0 65.4 54.7 62.1 71.2 80.5
Table6 | Textrecognitionaccuracy(%)onourin-housebenchmark(15categories). Red and
blue cellsindicatethebestandsecond-bestresultspercolumn,respectively.
Abbreviations:CN:Chinese,EN:English,TC:TraditionalChinese,Anc.:AncientText,JP:Japanese,Conf.:
ConfusableCharacters,Spec.:SpecialCharacters,Gen.:GeneralScenes,Pin.:Pinyin,Art.:ArtisticText,Indus.:
IndustrialCharacters,Screen:ScreenDisplays,Card:PhysicalCardSurfaces.
PP-OCRv6_mediumachieves83.2%weightedaverage,outperformingPP-OCRv5_server
by+5.1%absolutewithfewerparameters. Thegainsareparticularlypronouncedoncategories
requiringstrongmultilingualandcontextualunderstanding: Japanese(+16.8%),Ancienttext
(+12.0%),andScreendisplays(+14.4%). PP-OCRv6_small(5.2M)surpassesPP-OCRv5_server
(21M) by +3.2% with 4× fewer parameters, demonstrating the architectural efficiency of LC-
NetV4.
ComparedtoVLMs,theperformancegapissubstantial. Thebest-performingVLM(Qwen3-
VL-235B,74.9%)trailsPP-OCRv6_mediumby8.3%,despitehavingapproximately6800×more
parameters. EvenPP-OCRv6_tiny(1.1M)exceedsfourofthefiveVLMsinweightedaverage,
trailing only Qwen3-VL-235B by 1.4%. VLMs exhibit particularly poor performance on low-
resource categories such as Ancient text (Gemini: 18.0%, MiniMax: 2.2%) and Handwritten
Chinese(GPT-5.5: 19.2%),indicatingthatthesecategoriesrequirespecializedsupervision.
12

3.3.2. HallucinationEvaluation
AcriticaladvantageofspecializedOCRmodelsoverVLMsistheabsenceoftexthallucination—
generatingtextnotpresentintheinputimage. Table7evaluatesthisonourcuratedhallucination
benchmark,whereaccuracymeasurestherateofcorrectoutputswithouthallucinatedcontent.
| Type | Model         |     | Accuracy(%) |     |
| ---- | ------------- | --- | ----------- | --- |
|      | Qwen3-VL-235B |     | 80.56       |     |
|      | GPT-5.5       |     | 78.00       |     |
VLMs
|          | Kimi-K2.6       |     | 85.00 |     |
| -------- | --------------- | --- | ----- | --- |
|          | MiniMax-M3      |     | 72.60 |     |
|          | PP-OCRv6_medium |     | 93.20 |     |
| PP-OCRv6 | PP-OCRv6_small  |     | 88.20 |     |
|          | PP-OCRv6_tiny   |     | 86.80 |     |
Table7 | Hallucinationevaluation. Higheraccuracyindicateslesshallucination.
PP-OCRv6_mediumachieves93.2%accuracyonthehallucinationbenchmark,compared
to 85.0% for Kimi-K2.6, 80.6% for Qwen3-VL-235B, and 72.6% for MiniMax-M3. This gap
reflectsastructuraldifference: PP-OCRv6’sCTC+NRTRdecodingarchitectureproducesoutputs
groundedinvisualfeatures,whereasVLMs’auto-regressivegenerationmayproduceplausible
butnon-existenttext. Thischaracteristicisparticularlyimportantfordata-sensitiveapplications
suchasfinancialdocuments,medicalrecords,andlegaltextextraction.
3.3.3. RobustnesstoCropMarginVariation
InpracticalOCRpipelines,thetextdetectionmoduleproducesboundingboxeswithvarying
margins around the actual text content. Depending on the detection model’s behavior and
post-processing parameters, the cropped text image may be tightly clipped to the character
boundaries or include substantial background padding. A robust recognition model should
produceconsistentpredictionsregardlessofhowmuchmarginsurroundsthetext. Toevaluate
this,wemeasurerecognitionconsistencyacrossdifferentcropmargins: foreachtestsample,
wegeneratemultiplecropswithprogressivelylooserboundariesandreportthepercentageof
samplesthatyieldidenticalpredictionsacrossallmarginsettings(Table8).
| Model           |     | Consistency(%) |     | Δvs. v5 |
| --------------- | --- | -------------- | --- | ------- |
| PP-OCRv3_mobile |     | 31.05          |     | –       |
| PP-OCRv4_server |     | 45.69          |     | –       |
| PP-OCRv4_mobile |     | 43.41          |     | –       |
| PP-OCRv5_server |     | 54.82          |     | –       |
| PP-OCRv5_mobile |     | 57.74          |     | –       |
| PP-OCRv6_medium |     | 75.32          |     | +20.5   |
| PP-OCRv6_small  |     | 67.80          |     | +10.1   |
| PP-OCRv6_tiny   |     | 44.80          |     | –       |
|
Table8 Cropmarginrobustness(%). Higherisbetter. Measuresthepercentageofsampleswith
consistentrecognitionresultsacrossvaryingcropboundaries. PP-OCRv6demonstrates
substantiallyimprovedrobustnesstoboundingboxvariations.
PP-OCRv6_mediumachieves75.32%consistency,a+20.5%improvementoverPP-OCRv5_server
(54.82%). ThisimprovementsuggeststhatLCNetV4’sMetaFormerarchitectureandLightSVTR’s
13

local-globalattentionmechanismproducefeaturerepresentationsthatarelesssensitivetoinput
crop variations. The trend is consistent across the series: v3 (31.05%) → v4 (45.69%) → v5
(54.82%)→v6(75.32%),showingsteadyprogresswitheachgeneration.
3.4. End-to-EndSystemInferenceSpeed
Webenchmarktheend-to-endOCRpipeline(detection+recognition)on200imagescomprising
bothgeneralsceneanddocumentimages. ThemeasurementincludesimageI/Ofromdisk,pre-
processing,modelinference,andpost-processing. ThesoftwareenvironmentisPaddlePaddle
3.2.1,ONNXRuntime1.23.2(CUDA12.6),OpenVINO2025.0,andTensorRT8.6.1(CUDA11.8,
| paddle2onnx2.0.2rc3). | ResultsaresummarizedinTable9. |     |     |     |     |     |     |
| --------------------- | ----------------------------- | --- | --- | --- | --- | --- | --- |
Hardware Backend PP-OCRv6_medium PP-OCRv6_small PP-OCRv6_tiny PP-OCRv5_server PP-OCRv5_mobile PP-OCRv4_mobile
|     | PaddlePaddle | 0.29 | 0.25 | 0.13 | 0.32 | 0.25 | 0.14 |
| --- | ------------ | ---- | ---- | ---- | ---- | ---- | ---- |
NVIDIAA100
|                | TensorRT     | –                                               | 0.32 | 0.16 | –    | 0.33 | 0.16 |
| -------------- | ------------ | ----------------------------------------------- | ---- | ---- | ---- | ---- | ---- |
|                | PaddlePaddle | 0.72                                            | 0.49 | 0.21 | 0.66 | 0.50 | 0.25 |
| NVIDIAV100     | ONNXRuntime  | 0.67                                            | 0.53 | 0.29 | 0.77 | 0.46 | 0.27 |
|                | TensorRT     | 0.77                                            | 0.60 | 0.23 | 0.73 | 0.59 | 0.27 |
|                | PaddlePaddle | 2.05                                            | 0.79 | 0.32 | 2.04 | 0.80 | 0.62 |
| IntelXeon8350C | OpenVINO     | 1.40                                            | 0.59 | 0.20 | 7.30 | 0.78 | 0.60 |
|                | ONNXRuntime  | 3.31                                            | 0.61 | 0.22 | 6.36 | 0.61 | 0.49 |
|                | PaddlePaddle | 8.82                                            | 3.07 | 0.96 | >10  | 5.82 | 5.65 |
| AppleM4        | ONNXRuntime  | 5.55                                            | 1.29 | 0.35 | 7.20 | 1.10 | 1.02 |
|                | Table9       | | End-to-endOCRpipelineinferencespeed(s/image). |      |      |      |      |      |
Table 9 reveals several trends. First, PP-OCRv6_medium consistently matches or outper-
formsPP-OCRv5_serveracrossalltestedconfigurations: 1.1×fasteronA100(0.29svs. 0.32s),
1.15×onV100ONNXRuntime(0.67svs. 0.77s),and5.2×onIntelXeonOpenVINO(1.40svs.
7.30s). Second,PP-OCRv6_smallmatchesPP-OCRv5_mobileinlatencyonmostplatformswhile
deliveringhigheraccuracy;itis1.9×fasteronAppleM4PaddlePaddle(3.07svs. 5.82s)and1.3×
onIntelXeonOpenVINO(0.59svs. 0.78s). Third,PP-OCRv6_tinyisthefastestmodelacrossall
platforms,achieving6.1×speedupoverPP-OCRv5_mobileonAppleM4PaddlePaddle(0.96svs.
5.82s),3.9×onIntelXeonOpenVINO(0.20svs.
|     |     |     |     | 0.78s),andreaching0.13sonA100. |     |     | Overall,the |
| --- | --- | --- | --- | ------------------------------ | --- | --- | ----------- |
depthwise-separablearchitectureofLCNetV4translatesintofavorablelatencycharacteristics
particularlyonCPUandunderoptimizedinferencebackendssuchasOpenVINO.
4. Conclusion
WepresentPP-OCRv6,alightweightOCRsystemthatadvancesaccuracythroughthecombina-
tionofarchitecturalinnovationanddata-centricoptimization. Experimentsdemonstratethat
PP-OCRv6_mediumachieves83.2%recognitionaccuracy(+5.1%overPP-OCRv5_server)and
86.2%detectionHmean(+4.6%overPP-OCRv5_server),whilePP-OCRv6_tiny(0.43Mdetection,
1.1Mrecognition)approachesPP-OCRv5_serverindetectionandremainscompetitiveforrecog-
nitionwithanorderofmagnitudefewerparameters. ComparedtoVLMs,PP-OCRv6achieves
higheraccuracywith6800×fewerparametersandproducessubstantiallylowerhallucination
rates(93.2%vs. 80.6%forQwen3-VL-235B).Theseresultsconfirmthatlightweightspecialized
OCR systems, when equipped with modern architecture designs and curated training data,
remainthepracticalchoiceforproductiondeploymentinthelarge-modelera.
Infuturework,weplantoreleaseaPP-OCRv6_largemodelwithgreatercapacity,higher
accuracy,andbroaderlanguagecoveragebeyondthecurrent50languages.
14

References
[1] JoshAchiam,StevenAdler,SandhiniAgarwal,LamaAhmad,IlgeAkkaya,FlorenciaLeoniAleman,
DiogoAlmeida,JankoAltenschmidt,SamAltman,ShyamalAnadkat,etal. Gpt-4technicalreport.
arXivpreprintarXiv:2303.08774,2023.
[2] AnYang,AnfengLi,BaosongYang,BeichenZhang,BinyuanHui,BoZheng,BowenYu,ChangGao,
ChengenHuang,ChenxuLv,etal. Qwen3technicalreport. arXivpreprintarXiv:2505.09388,2025.
[3] Yuning Du, Chenxia Li, Ruoyu Guo, Xiaoting Yin, Weiwei Liu, Jun Zhou, Yifan Bai, Zilin Yu,
YehuaYang,QingqingDang,etal. Pp-ocr: Apracticalultralightweightocrsystem. arXivpreprint
arXiv:2009.09941,2020.
[4] YuningDu,ChenxiaLi,RuoyuGuo,ChengCui,WeiweiLiu,JunZhou,BinLu,YehuaYang,Qiwen
Liu,XiaoguangHu,etal. Pp-ocrv2: Bagoftricksforultralightweightocrsystem. arXivpreprint
arXiv:2109.03144,2021.
[5] ChenxiaLi,WeiweiLiu,RuoyuGuo,XiaotingYin,KaitaoJiang,YongkunDu,YuningDu,Lingfeng
Zhu, Baohua Lai, Xiaoguang Hu, et al. Pp-ocrv3: More attempts for the improvement of ultra
lightweightocrsystem. arXivpreprintarXiv:2206.03001,2022.
[6] ChengCui,YuboZhang,TingSun,XueqingWang,HongenLiu,ManhuiLin,YueZhang,Tingquan
Gao,ChangdaZhou,JiaxuanLiu,etal.Pp-ocrv5:Aspecialized5m-parametermodelrivalingbillion-
parametervision-languagemodelsonocrtasks. InProceedingsoftheIEEE/CVFConferenceon
ComputerVisionandPatternRecognition,pages2467–2476,2026.
[7] WeihaoYu,MiLuo,PanZhou,ChenyangSi,YichenZhou,XinchaoWang,JiashiFeng,andShuicheng
Yan. Metaformerisactuallywhatyouneedforvision. InProceedingsoftheIEEE/CVFconference
oncomputervisionandpatternrecognition,pages10819–10829,2022.
[8] AoWang,HuiChen,ZijiaLin,JungongHan,andGuiguangDing. Repvit: Revisitingmobilecnn
fromvitperspective. InProceedingsoftheIEEE/CVFconferenceoncomputervisionandpattern
recognition,pages15909–15920,2024.
[9] ChengCui,TingquanGao,ShengyuWei,YuningDu,RuoyuGuo,ShuilongDong,BinLu,Ying
Zhou,XueyingLv,QiwenLiu,etal. Pp-lcnet: Alightweightcpuconvolutionalneuralnetwork.
arXivpreprintarXiv:2109.15099,2021.
[10] Mark Sandler, Andrew Howard, Menglong Zhu, Andrey Zhmoginov, and Liang-Chieh Chen.
Mobilenetv2: Invertedresidualsandlinearbottlenecks. InProceedingsoftheIEEEconferenceon
computervisionandpatternrecognition,pages4510–4520,2018.
[11] XiaohanDing,XiangyuZhang,NingningMa,JungongHan,GuiguangDing,andJianSun. Repvgg:
Makingvgg-styleconvnetsgreatagain. InProceedingsoftheIEEE/CVFconferenceoncomputer
visionandpatternrecognition,pages13733–13742,2021.
[12] Jie Hu, Li Shen, and Gang Sun. Squeeze-and-excitation networks. In Proceedings of the IEEE
conferenceoncomputervisionandpatternrecognition,pages7132–7141,2018.
[13] Tsung-Yi Lin, Priya Goyal, Ross Girshick, Kaiming He, and Piotr Dollár. Focal loss for dense
object detection. In Proceedings of the IEEE international conference on computer vision, pages
2980–2988,2017.
[14] Fausto Milletari, Nassir Navab, and Seyed-Ahmad Ahmadi. V-net: Fully convolutional neural
networksforvolumetricmedicalimagesegmentation. In2016fourthinternationalconferenceon
3Dvision(3DV),pages565–571.Ieee,2016.
[15] XiaohanDing,YiyuanZhang,YixiaoGe,SijieZhao,LinSong,XiangyuYue,andYingShan. Unire-
plknet: Auniversalperceptionlarge-kernelconvnetforaudiovideopointcloudtime-seriesand
image recognition. In Proceedings of the IEEE/CVF conference on computer vision and pattern
recognition,pages5513–5524,2024.
15

[16] Chen-YuLee,SainingXie,PatrickGallagher,ZhengyouZhang,andZhuowenTu.Deeply-supervised
nets. InArtificialintelligenceandstatistics,pages562–570.Pmlr,2015.
[17] AbhinavShrivastava,AbhinavGupta,andRossGirshick. Trainingregion-basedobjectdetectors
withonlinehardexamplemining. InProceedingsoftheIEEEconferenceoncomputervisionand
patternrecognition,pages761–769,2016.
[18] WenyangHu,XiaocongCai,JunHou,ShuaiYi,andZhipingLin.Gtc:Guidedtrainingofctctowards
efficientandaccuratescenetextrecognition. InProceedingsoftheAAAIconferenceonartificial
intelligence,volume34,pages11005–11012,2020.
[19] Fenfen Sheng, Zhineng Chen, and Bo Xu. Nrtr: A no-recurrence sequence-to-sequence model
forscenetextrecognition. In2019Internationalconferenceondocumentanalysisandrecognition
(ICDAR),pages781–786.IEEE,2019.
16

Appendix
A. Language Support
Table 10 compares language coverage across PP-OCR versions. PP-OCRv3/v4 support only
SimplifiedChineseandEnglish;PP-OCRv5addsTraditionalChineseandJapanese;PP-OCRv6
medium/small further incorporate 46 Latin-script languages by adding approximately 200
diacritical characters to the dictionary. The tiny model omits Japanese to avoid the ∼4,000
Kanji/Kanaentriesthatwoulddisproportionatelyenlargeits1.1M-parameteroutputlayer.
Model #Lang SupportedLanguages
PP-OCRv3_mobile_rec 2 SimplifiedChinese,English
PP-OCRv4_mobile_rec 2 SimplifiedChinese,English
PP-OCRv4_server_rec 2 SimplifiedChinese,English
PP-OCRv5_server_rec 4 Simplified Chinese, Traditional Chinese, English,
Japanese
PP-OCRv5_mobile_rec 4 Simplified Chinese, Traditional Chinese, English,
Japanese
PP-OCRv6_medium_rec 50 Simplified Chinese, Traditional Chinese, English,
Japanese,French,German,Italian,Spanish,Portuguese,
Dutch,Polish,Romanian,Czech,Swedish,Norwegian,
Danish, Finnish, Hungarian, Turkish, Vietnamese, In-
donesian,Malay,Azerbaijani,Afrikaans,Bosnian,Croa-
tian,Welsh,Estonian,Irish,Icelandic,Kurdish,Lithua-
nian, Latvian, Maltese, Maori, Occitan, Slovak, Slove-
nian,Albanian,Swahili,Tagalog,Uzbek,Latin,Serbian
(Latin),Catalan,Basque,Galician,Luxembourgish,Ro-
mansh,Quechua
PP-OCRv6_small_rec 50 Simplified Chinese, Traditional Chinese, English,
Japanese,French,German,Italian,Spanish,Portuguese,
Dutch,Polish,Romanian,Czech,Swedish,Norwegian,
Danish, Finnish, Hungarian, Turkish, Vietnamese, In-
donesian,Malay,Azerbaijani,Afrikaans,Bosnian,Croa-
tian,Welsh,Estonian,Irish,Icelandic,Kurdish,Lithua-
nian, Latvian, Maltese, Maori, Occitan, Slovak, Slove-
nian,Albanian,Swahili,Tagalog,Uzbek,Latin,Serbian
(Latin),Catalan,Basque,Galician,Luxembourgish,Ro-
mansh,Quechua
PP-OCRv6_tiny_rec 49 Simplified Chinese, Traditional Chinese, English,
French, German, Italian, Spanish, Portuguese, Dutch,
Polish,Romanian,Czech,Swedish,Norwegian,Danish,
Finnish,Hungarian,Turkish,Vietnamese,Indonesian,
Malay,Azerbaijani,Afrikaans,Bosnian,Croatian,Welsh,
Estonian,Irish,Icelandic,Kurdish,Lithuanian,Latvian,
Maltese,Maori,Occitan,Slovak,Slovenian,Albanian,
Swahili,Tagalog,Uzbek,Latin,Serbian(Latin),Catalan,
Basque,Galician,Luxembourgish,Romansh,Quechua
Table10 | LanguagesupportcomparisonacrossPP-OCRrecognitionmodels. “#Lang”indicates
thetotalnumberoflanguagessupportedbyasingleunifiedmodel.
Tovalidatethemultilingualcapability,weevaluatePP-OCRv6ondedicatedEnglishand
17

Latin-scriptbenchmarks(Table11). PP-OCRv6_mediumachieves88.4%ontheEnglishbench-
markand88.0%ontheLatinbenchmark,outperformingbothPP-OCRv5’slanguage-specific
models (en_PP-OCRv5_mobile: 86.0%, latin_PP-OCRv5_mobile: 81.4%) and the PP-OCRv5
mainmodels(server: 79.5%,mobile: 78.3%onEnglish)whileusingasingleunifiedmodelrather
thanseparateper-languagemodels.
| Model                 | English(%) | Latin(%) |
| --------------------- | ---------- | -------- |
| PP-OCRv5_server       | 79.5       | –        |
| PP-OCRv5_mobile       | 78.3       | –        |
| en_PP-OCRv5_mobile    | 86.0       | –        |
| latin_PP-OCRv5_mobile | 77.8       | 81.4     |
| PP-OCRv6_medium       | 88.4       | 88.0     |
| PP-OCRv6_small        | 86.3       | 84.0     |
| PP-OCRv6_tiny         | 77.3       | 63.8     |
Table11 | Recognitionaccuracy(%)onEnglishandLatin-scriptevaluationbenchmarks.
PP-OCRv6usesasingleunifiedmodelforalllanguages,whilePP-OCRv5requiresseparate
language-specificmodelsforoptimalEnglish/Latinperformance.
18

B. Speed Comparison of Text Detection Models
We further evaluate the inference speed of PP-OCRv6 and PP-OCRv5 text detection models
using the PaddleX Inference Benchmark platform. The benchmark is conducted on a server
equippedwithIntelXeonGold6271CCPUsandNVIDIATeslaV100-SXM2-32GBGPUs. GPU
latencyismeasuredwiththePaddleinferencebackend,whileCPUONNXlatencyismeasured
withthePaddleXONNXRuntimebackend.
Foreachexporteddetectionmodel,theplatformrunsbatch-size-oneinferenceonsquare
inputsfrom512to2048pixels. Alllatencynumbersareaveragedover30measurediterations
after 15 warm-up iterations. Since the benchmark records latency only, this section analyzes
inferencespeedratherthanaccuracy.
250
200
150
100
50
0
512 640 768 896 1024 1152 1280 1408 1536 1664 1792 1920 2048
Input resolution
)sm(
emit
ecnerefnI
GPU inference
PP-OCRv6_medium (15.5M) 3000
PP-OCRv5_server (22M)
PP-OCRv6_small (2.48M)
PP-OCRv5_mobile (1.19M) 2500
PP-OCRv6_tiny (0.43M)
2000
1500
1000
500
0
512 640 768 896 1024 1152 1280 1408 1536 1664 1792 1920 2048
Input resolution
(a)GPUinference.
)sm(
emit
ecnerefnI
CPU ONNX inference
PP-OCRv6_medium (15.5M)
PP-OCRv5_server (22M)
PP-OCRv6_small (2.48M)
PP-OCRv5_mobile (1.19M)
PP-OCRv6_tiny (0.43M)
(b)CPUONNXinference.
Figure6 | InferencetimecomparisonofPP-OCRv6andPP-OCRv5textdetectionmodelsunder
differentinputresolutions.
As shown in Figure 6, PP-OCRv6_medium is consistently faster than PP-OCRv5_server
under both backends. At the 2048 input resolution, PP-OCRv6_medium takes 106.89 ms on
GPUcomparedwith253.52msforPP-OCRv5_server,correspondingtoa2.37×speedup. Under
CPU ONNX inference, PP-OCRv6_medium takes 2327.23 ms compared with 3034.93 ms for
PP-OCRv5_server,yieldinga1.30×speedup.
ThelighterPP-OCRv6tiersprovidedifferentspeed-capacitytrade-offs. PP-OCRv6_small
is close to PP-OCRv5_mobile in GPU latency at 2048 resolution (42.70 ms vs. 37.36 ms) and
is slightly faster under CPU ONNX inference (654.25 ms vs. 687.98 ms). PP-OCRv6_tiny
achieves the lowest CPU ONNX latency among all compared models, reaching 317.06 ms at
2048resolution. OnGPU,however,thetinymodelisnotalwaysfasterthanthesmallmodel;
forexample,at1024resolutionPP-OCRv6_smalltakes12.48mswhilePP-OCRv6_tinytakes
12.83ms. ThisindicatesthatpracticalGPUlatencyisaffectednotonlybymodelsize,butalso
byoperatorfusion,parallelism,kernelscheduling,andhardwareutilization.
Acrossbothbackends,increasingtheinputresolutionfrom512to2048leadstoamonotonic
increaseinlatencyforallmodels,andthegapbetweenmodeltiersbecomesmorepronouncedat
highresolution. ThePP-OCRv5_servermodelshowsthesteepestgrowth,whilethePP-OCRv6
familymaintainsamorefavorablespeed-capacitybalanceacrossresolutions.
19

C. Ablation Studies
C.1. LCNetV4Backbone
Weisolatethecontributionofeachbackbonedesignchoicebyprogressivelyupgradingfrom
PP-OCRv5_mobile (LCNetV3, scale=0.95) to the final LCNetV4. All models use the same
EncoderWithSVTRneckandaretrainedonarepresentativesubset(approximately20%ofthe
fulltrainingdata)for50epochstoenablerapiditeration. Recognitionaccuracyismeasuredon
thein-housebenchmarksubset.
| Configuration                    |     |     | Acc. (%) | Δ   |
| -------------------------------- | --- | --- | -------- | --- |
| LCNetV3(PP-OCRv5_mobilebaseline) |     |     | 76.01    | –   |
+MetaFormer-styleblock(Token/ChannelMixerseparation) 78.24 +2.23
| +RepDWConvintokenmixer             |     |     | 78.30 | +0.06 |
| ---------------------------------- | --- | --- | ----- | ----- |
| +Multi-branchStemBlock             |     |     | 78.96 | +0.66 |
| +Per-tierdepth/widthconfiguration  |     |     | 79.21 | +0.25 |
| +BNzero-initonchannelmixercompress |     |     | 79.35 | +0.14 |
|
Table12 Backboneablationontherecognitiontask. Eachrowaddsonedesignchangetothe
previousconfiguration. Theneck(EncoderWithSVTR)anddecoderareheldconstant
throughout.
TheMetaFormer-styledecompositioncontributesthelargestsinglegain(+2.23%),confirming
thatseparatingspatialaggregationfromchannelinteractionyieldssubstantiallybetterrepresen-
tationsunderthesameparameterbudget. Themulti-branchStemBlockadds+0.66%byprovid-
ingricherlow-levelfeaturesthroughparallelMaxPoolandconvolutionpaths. RepDWConv
contributesamodest+0.06%inaccuracy;itsprimaryvalueiszero-costinferenceregularization
throughtheimplicitmulti-scaleensembleduringtraining. Theexplicitper-tierdepth/width
design (+0.25%) and BN zero-init (+0.14%) provide cumulative gains that reflect improved
trainingdynamicsforthedeeperLCNetV4configurations.
C.2. TextDetection
Toverifytheeffectivenessofeachproposedstrategy,wefirstconductablationexperimentson
one-fifthofthefulldetectiontrainingdataforrapiditeration,startingfromthePP-OCRv5_mobile_det
baseline. Aftervalidatingthearchitectureandlosscomponentsunderthisreduced-datasetting,
wetrainthefinalconfigurationwiththefulltrainingdata. ResultsareshowninTable13.
| Configuration | Params | Hmean(%) | Δ   |     |
| ------------- | ------ | -------- | --- | --- |
Ablationwith1/5trainingdata
| Baseline(PP-OCRv5_mobile_det) | 1.19M | 77.84 | –     |     |
| ----------------------------- | ----- | ----- | ----- | --- |
| +LCNetV4Backbone              | 2.53M | 79.37 | +1.53 |     |
| +RepLKFPN                     | 2.48M | 79.75 | +0.38 |     |
| +AuxiliaryDeepSupervision     | –     | 80.28 | +0.53 |     |
| +FocalLoss                    | –     | 81.43 | +1.15 |     |
| +FullDataTraining             | –     | 84.12 | +2.69 |     |
Table13 | AblationstudyforPP-OCRv6_smalltextdetection. Eachrowaddsonestrategyontop
ofthepreviousconfiguration.
AsshowninTable13,upgradingthebackbonefromLCNetV3toLCNetV4bringsasignifi-
20

cantimprovementof1.53%Hmean, indicatingimprovedfeatureextractioncapabilityofthe
newbackbone. ReplacingRSEFPNwithRepLKFPNfurtherimprovesHmeanby0.38%while
slightlyreducingmodelparametersfrom2.53Mto2.48M,demonstratingtheefficiencyofthe
depthwise-separablelarge-kerneldesign. AuxiliarydeepsupervisionandFocalLosscontribute
complementary gains of 0.53% and 1.15%, respectively. With the full training data, the final
modelreaches84.12%Hmean,improvingoverthereduced-dataconfigurationby2.69%and
overthePP-OCRv5_mobile_detbaselineby6.28%.
C.3. TextRecognition
Weevaluatetherecognition-specificdesignchoices(neckanddecoder)onthefinalLCNetV4
backbone. Allexperimentsusethesametrainingsubsetandscheduleasthebackboneablation
above.
| Configuration | Acc. (%) | Δ   |
| ------------- | -------- | --- |
Neckdesign
| EncoderWithSVTR(PP-OCRv5,concatskip)   | 79.35 | –     |
| -------------------------------------- | ----- | ----- |
| EncoderWithLightSVTR(additiveskiponly) | 79.77 | +0.42 |
| EncoderWithLightSVTR(+DWConv1×7)       | 80.24 | +0.89 |
| Noneck(reshape+FC,tinyreference)       | 74.52 | −4.83 |
Decoderconfiguration(withLightSVTRneck)
| CTConly                  | 79.08 | –     |
| ------------------------ | ----- | ----- |
| CTC+NRTR-384(multi-head) | 80.24 | +1.16 |
| CTC+NRTR-512(mediumonly) | 80.61 | +1.53 |
Knowledgedistillation(tinymodel,noneck)
| Tinywithoutdistillation       | 71.83 | –     |
| ----------------------------- | ----- | ----- |
| Tiny+CTCKLdistillation(𝜆=1.0) | 74.52 | +2.69 |
Table14 | Recognitionneckanddecoderablation. Thebackbone(LCNetV4-small)isfixed. Each
sectionvariesonecomponentwhileholdingothersconstant.
Replacingtheconcatenation-basedskipinEncoderWithSVTRwithalightweightadditive
connectionimprovesaccuracyby+0.42%whilereducingneckparameters. AddingtheDWConv
1×7localcontextlayerbeforeglobalattentionprovidesafurther+0.47%,confirmingthatexplicit
localhorizontalmodelingiscomplementarytoglobalself-attentionforsequentialtextfeatures.
Removingtheneckentirelycausesa4.83%drop,indicatingthatsequencemodelingintheneck
isessentialformedium/smallcapacitymodels.
Forthedecoder,themulti-headCTC+NRTRdesignoutperformsCTC-onlyby+1.16%,as
theNRTRbranchactsasanimplicitlanguagemodelthatregularizesthesharedencoderduring
trainingwithoutaddinginferencecost. IncreasingtheNRTRdimensionfrom384to512forthe
mediummodelyieldsanadditional+0.37%.
Forthetinymodel,CTClogitdistillationfromthevocabulary-matchedmediumteacherpro-
vides+2.69%accuracy,effectivelyrecoveringmuchofthecapacitygapintroducedbyremoving
theneck.
21

D. Qualitative Analysis of Text Detection
Figure7presentsqualitativedetectionresultsacrossfourrepresentativechallengingscenarios.
WecomparePP-OCRv6_mediumwithPP-OCRv5_serverandtwostate-of-the-artVLMs(Gemini-
3.1-ProandGPT-5.5).
Figure7 | Qualitativecomparisonoftextdetectionresults. Columnsfromlefttoright:
PP-OCRv6_medium,PP-OCRv5_server,Gemini-3.1-Pro,andGPT-5.5. Coloredpolygons
indicatedetectedtextregions.
Thefourrowscovercurvedtextonatiresurface,densesmalltextonanelectronicdisplay,
artistic/decorative fonts, and business cards, respectively. PP-OCRv6_medium consistently
producescompleteandaccuratepolygondetectionsacrossallscenarios. Forthecurvedtiretext,
PP-OCRv5missesseveraltextinstances,whilebothVLMsproduceoverlytightboundingboxes
that fail to cover the full text extent. In the electronic display scene, PP-OCRv5 misses some
textelements,Gemini-3.1-Profailstodetectsmall-sizedcharacters,andGPT-5.5generatesfalse
positivesbyenclosingnon-textregionssuchasiconsandsymbols. Fortheartisticfontscene,
bothPP-OCRv5andGemini-3.1-Promisstextinstances. Inthebusinesscardscene,PP-OCRv5
exhibitsmisseddetections,Gemini-3.1-Proproducesmisalignedboundingboxesthatdonot
correspondtotheactualtextpositions,andGPT-5.5usesaxis-alignedboxesthatpoorlyfitthe
orientedtextlines.
These visualizations illustrate the different failure modes of each approach: PP-OCRv5
primarilysuffersfrommisseddetectionsinchallengingscenarios,whileVLMsexhibitinaccurate
localization—eitherproducingoverlytightboxes,misalignedregions,orfalsepositivesonnon-
textcontent. TheseobservationsareconsistentwiththequantitativegapsinTable4.
22

E. Hallucination Visualization Comparison with VLMs
Figure8presentsqualitativeexamplescomparingPP-OCRv6_mediumwithseveralVLMson
ourhallucinationevaluationset. ThekeyobservationisthatVLMstendto“correct”whatthey
perceiveasspellingorgrammaticalerrorsinthesourceimage,producingtextthatislinguisti-
callyplausiblebutfactuallyinconsistentwiththevisualinput. Incontrast,PP-OCRv6_medium
faithfullyreproducestheexacttextcontent—includingdeliberatemisspellings,non-standard
characterusage,andrepeatedcharacters—withoutinjectinglinguisticpriors.
This behavior reflects a fundamental architectural difference: PP-OCRv6’s CTC+NRTR
decodingisgroundedinframe-levelvisualfeatureswithoutauto-regressivelanguagemodeling,
producingoutputsstrictlyconditionedontheinputimage. VLMs,bycontrast,relyonstrong
languagepriorsthatcanoverridevisualevidencewhenthetwoconflict.
Figure8 | HallucinationcomparisonbetweenPP-OCRv6_mediumandVLMs. Foreach
example,theinputimage(left)containstextwithnon-standardspellingorrepeatedcharacters.
✓
PP-OCRv6_mediumfaithfullyreproducestheexactvisualcontent( ),whileVLMs
(MiniMax-M3,GPT-5.5,Qwen3-VL-235B,Kimi-K2.6)modifythetextbasedonlinguisticpriors
✗
( ),introducinghallucinatedcorrectionsnotpresentintheimage. Redcharactershighlight
discrepanciesfromthegroundtruth.
23

F. Qualitative Comparison with PP-OCRv5
Figures9–14presentside-by-sideend-to-endOCRresultscomparingPP-OCRv6_mediumand
PP-OCRv5_server across diverse real-world scenarios, covering Chinese, English, Japanese,
artisticfonts,industrialcharacters,rotatedtext,pinyin,dot-matrixcharacters,specialcharacters,
andgeneralscenes. Eachfigureshowstheinputimagealongsidethedetectionandrecognition
outputsofbothsystems.
Figure9 | QualitativecomparisonbetweenPP-OCRv6andPP-OCRv5(a).
24

Figure10 | QualitativecomparisonbetweenPP-OCRv6andPP-OCRv5(b).
25

Figure11 | QualitativecomparisonbetweenPP-OCRv6andPP-OCRv5(c).
26

Figure12 | QualitativecomparisonbetweenPP-OCRv6andPP-OCRv5(d).
27

Figure13 | QualitativecomparisonbetweenPP-OCRv6andPP-OCRv5(e).
28

Figure14 | QualitativecomparisonbetweenPP-OCRv6andPP-OCRv5(f).
29

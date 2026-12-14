|     |     | PaddleOCR |     | 3.0 | Technical |     | Report |     |     |     |
| --- | --- | --------- | --- | --- | --------- | --- | ------ | --- | --- | --- |
ChengCui,TingSun,ManhuiLin,TingquanGao,YuboZhang,JiaxuanLiu,
XueqingWang,ZelunZhang,ChangdaZhou,HongenLiu,YueZhang,WenyuLv,
KuiHuang,YichaoZhang,JingZhang,JunZhang,YiLiu,DianhaiYu,YanjunMa
PaddlePaddleTeam,BaiduInc.
paddleocr@baidu.com
|     | SourceCode: |     | https://github.com/PaddlePaddle/PaddleOCR |     |     |     |     |     |     |     |
| --- | ----------- | --- | ----------------------------------------- | --- | --- | --- | --- | --- | --- | --- |
https://paddlepaddle.github.io/PaddleOCR
Document:
5202 luJ 8  ]VC.sc[  1v59550.7052:viXra Models&OnlineDemo: https://huggingface.co/PaddlePaddle
Abstract
ThistechnicalreportintroducesPaddleOCR3.0,anApache-licensedopen-source
toolkitforOCRanddocumentparsing. Toaddressthegrowingdemandfordocu-
mentunderstandingintheeraoflargelanguagemodels,PaddleOCR3.0presents
three major solutions: (1) PP-OCRv5 for multilingual text recognition, (2) PP-
StructureV3 for hierarchical document parsing, and (3) PP-ChatOCRv4 for key
informationextraction. Comparedtomainstreamvision-languagemodels(VLMs),
thesemodelswithfewerthan100millionparametersachievecompetitiveaccuracy
and efficiency, rivaling billion-parameter VLMs. In addition to offering a high-
quality OCR model library, PaddleOCR 3.0 provides efficient tools for training,
inference, and deployment, supports heterogeneous hardware acceleration, and
enablesdeveloperstoeasilybuildintelligentdocumentapplications.
|                 | 1-EditDist | Params (B) |       |     |                    |       | EN    | ZH    |       |     |
| --------------- | ---------- | ---------- | ----- | --- | ------------------ | ----- | ----- | ----- | ----- | --- |
| 0.85            | 72 80      | 78         | 80    | 100 | Params≈5/1000of    |       |       |       |       |     |
|                 |            |            |       |     | 0.9 Qwen2.5-VL-72B |       |       |       |       |     |
| 0.80.804        | 0.804      |            |       |     | 0.855              |       |       |       |       |     |
|                 | 0.781      | 0.768      |       |     | 0.85 0.852         |       | 0.834 |       |       |     |
|                 |            |            | 7     | 10  | 0.8 0.794          | 0.788 |       |       |       |     |
| 0.75            |            | 0.744      | 0.732 |     |                    | 0.786 | 0.767 |       |       |     |
|                 |            | 3          |       |     | )B(smaraP 0.75     | 0.739 |       |       | 0.732 |     |
| tsiDtidE-1 0.7  |            |            | 0.692 |     |                    |       |       | 0.713 |       |     |
|                 |            |            |       | 1   | tsiDtidE-1 0.7     |       | 0.69  |       | 0.664 |     |
| 0.65            |            |            |       | 0.5 | 0.65               |       |       |       |       |     |
| Params≈1/1000of |            |            | 0.635 |     |                    |       |       | 0.601 |       |     |
| Qwen2.5-VL-72B  |            |            |       |     | 0.6                |       |       | 0.589 |       |     |
| 0.6             |            |            |       | 0.1 | 0.55               |       |       |       | 0.561 |     |
0.07
| 0.55 |     |     |     |      | 0.5  |     |     |     |     |       |
| ---- | --- | --- | --- | ---- | ---- | --- | --- | --- | --- | ----- |
|      |     |     |     |      | 0.45 |     |     |     |     | 0.444 |
| 0.5  |     |     |     | 0.01 |      |     |     |     |     | 0.411 |
PP-OCRv5 5 en2.5-VL-72B Gemini-0605 InternVL3-78B Kimi-VL-A3B RolmOCR-7B o OT-OCR-0.5B PP-StructureV3 0. 4 0.091
PP-OCR v GPT4 P-StructureV3 Gemini2.5-Pro Qwen2.5-VL-72B MinerU-1.3.11 GPT4o GOT-OCR Mistral OCR Marker-1.2.3 Docling-2.14.0
P
| Q w |     |          | G   |     |     |     |                |     |     |     |
| --- | --- | -------- | --- | --- | --- | --- | -------------- | --- | --- | --- |
|     | (a) | PP-OCRv5 |     |     |     | (b) | PP-StructureV3 |     |     |     |
|
Figure1 PerformancecomparisonofPP-OCRv5andPP-StructureV3withtheirrespective
counterparts. TheevaluationsetforPP-OCRv5isourself-builtdataset,whichincludesmultiple
writingformatssuchasSimplifiedChinese,TraditionalChinese,ChinesePinyin,English,and
Japanese. TheevaluationsetforPP-StructureV3isOmniDocBench(Ouyangetal.,2025). The
term"1-EditDist"refersto1−EditDistance,whereahighervalueindicatesbetterperformance.

1. Introduction
OpticalCharacterRecognition(OCR)isafoundationaltechnologythatenablestheconversion
ofimagescontainingtext,scanneddocumentsintostructured,machine-readabletext. Itssignifi-
cancehasneverbeenmorepronouncedthaninthecurrenteraofartificialintelligence,where
massivevolumesofunstructuredvisualdataaregeneratedandconsumeddailyacrossscientific,
industrial,andsocialdomains. Therecentsurgeinlargelanguagemodels(LLMs)(Achiametal.,
2023;Baidu-ERNIE-Team,2025;Guoetal.,2025;Yangetal.,2025)andRetrieval-Augmented
Generation(RAG)systems(Lewisetal.,2020)hasfurtherelevatedthestrategicimportanceof
OCR:itisnolongersufficientforOCRsystemstomerelytranscribetextaccurately—theymust
nowserveascriticalenablersintheconstructionofhigh-qualitydatasets,facilitateknowledge
extraction,andactasbridgesbetweenthevisualandsemanticlayersofmodernAIsystems.
TheevolutionofOCRtechnologyreflectsthebroadertrajectoryofcomputervisionandnatu-
rallanguageprocessing. EarlyOCRsystems(CaseyandLecolinet,1996;Morietal.,1999),based
on hand-crafted features and rule-based heuristics, performed adequately under controlled
conditionsbutquicklyreachedtheirlimitswhenconfrontedwiththecomplexityanddiversity
ofreal-worldscenarios. Theadventofdeeplearning,particularlyconvolutionalneuralnetworks
(CNNs)andtheirderivatives,usheredinaneweraofdata-drivenOCR,enablingsubstantial
improvements in recognition accuracy, robustness, and adaptability(Goodfellow et al., 2014;
Shi et al., 2015). However, as large-scale AI applications proliferate, new requirements have
emerged: OCRenginesneedtohandleabroaderrangeofdocuments—fromhandwrittennotes
andmultilingualcontenttorareorhistoricalscripts,andcomplexlayoutswithtables,charts,
andembeddedimages. Furthermore,inindustrialandresearchsettingsalike,OCRisincreas-
inglyexpectedtosupportdownstreamtaskssuchasdocumentunderstanding,keyinformation
extraction(KIE),andsemanticsearch,oftenaspartofend-to-endintelligentworkflows.
Inrecentyears,therapidadvancementofLLMsandRAGsystemshasfundamentallytrans-
formedthelandscapeofinformationretrievalandknowledgemanagement. Thesesystemsrely
heavilyontheavailabilityofhigh-quality,diverse,andaccuratelylabeledtextualcorporafor
bothpre-trainingandinference. OCR,inthiscontext,isnotsimplyadataacquisitiontool,but
alinchpintechnologythatfuelstheentirepipeline—fromdigitizingvastarchivesofscientific
literaturetoenablingreal-timequestionansweringoverheterogeneousdocumentcollections.
TheaccuracyandcomprehensivenessofOCRoutputsdirectlyinfluencetheperformanceand
trustworthiness of LLM-based applications, especially in domains where information is pre-
dominantlysharedinscannedorimage-basedformats(e.g.,legaldocuments,historicalrecords,
scientificpapers,andbusinessforms). Moreover,RAGarchitectures,whichcombineretrieval
mechanismswithgenerativemodeling,areparticularlysensitivetothequalityofunderlying
document representations. Inadequate OCR can propagate errors, introduce noise, or omit
criticalcontent,therebyunderminingtheeffectivenessofretrievalandthefactualcorrectnessof
generatedresponses.
Despite these pressing needs, existing OCR solutions still face significant challenges in
practicaldeployment. Traditionalpipelinestypicallystrugglewithlow-qualityscans,complex
backgrounds, non-standard fonts, and multi-modal documents that blend text with figures,
tables,orhandwrittenannotations. Thediversityofreal-worldlanguages,scripts,andwriting
stylesfurthercomplicatestherecognitionprocess,requiringnotonlyrobustvisualmodelingbut
alsopowerfullanguageunderstandingcapabilities. Inaddition,industrialandresearchusers
increasinglydemandlightweight,easilydeployablesolutionsthatcanbeadaptedtodifferent
hardwareconstraintsandintegratedseamlesslywithlargerAIecosystems. Theopen-source
community has played a pivotal role in democratizing access to advanced OCR technology,
2

yetthereremainsagapbetweenacademicresearchprototypesandproduction-readysystems
capableofsupportingthestringentrequirementsofdatasetconstruction,RAGworkflows,and
large-scaledocumentintelligence.
PaddleOCR1.x&2.x: AdvancementsandInnovationsinOpen-SourceOCRTechnology
PaddleOCRhasemergedasaprominentopen-sourceprojectaddressingthesemultifaceted
challenges. Sinceitsinitialreleasein2020,PaddleOCRhasadheredtotheprinciplesofcompre-
hensivecoverage,end-to-endworkflow,andlightweightefficiency,settingnewstandardsfor
bothusabilityandtechnicalexcellenceintheOCRdomain. AnchoredbythePP-OCRseries,
PaddleOCR has evolved through multiple iterations—each pushing the boundaries of text
detection,recognition,anddocumentanalysis. EarlyversionssuchasPP-OCRv1(Duetal.,2020)
focusedonachievinganoptimalbalancebetweenaccuracyandspeed,makingOCRaccessible
forresource-constrainedenvironments. Subsequentreleases(PP-OCRv2(Duetal.,2021),v3(Li
et al., 2022b), and v4) incrementally improved recognition performance, extended language
coverage,andintroducedsophisticatedmodelsforhandwritingandrarecharacterrecognition.
A notable advancement has been the integration of document structural understanding via
the PP-Structure series, enabling PaddleOCR to move beyond text lines and paragraphs to
addresscomplexlayoutanalysis,tablestructurerecognition(e.g.,SLANet(Lietal.,2022a)),and
otheradvancedparsingtasks. ThesecapabilitieshavemadePaddleOCRacriticalenginefor
automateddocumentprocessing,intelligentarchiving,informationextraction,and,increasingly,
forsupportingthedatapipelinesofLLMsandRAGsystems.
TheadoptionandimpactofPaddleOCRinbothacademicandindustrialcommunitiesare
evidenced by its widespread use and vibrant developer ecosystem. With more than 50,000
starsonGitHubasofJune2025,anditsdeploymentasthecoreOCRengineinprojectssuch
as MinerU(Wang et al., 2024), RAGFlow(KevinHuSh, 2023), and UmiOCR(hiroi sora, 2022),
PaddleOCRhasbecomeanindispensabletoolfordigitizationinitiatives,knowledgemanage-
mentplatforms,andAI-drivendocumentanalysisworkflows. Notably,PaddleOCRhasplayed
acentralroleintheconstructionofhigh-qualitydocumentdatasetsforlargemodeltraining,
enabling researchers to assemble diverse, accurately annotated corpora spanning multiple
languages, domains, and document types. Its modular architecture and rich API ecosystem
facilitateseamlessintegrationwithRAGpipelines,whereefficientandaccurateOCRisessential
fordocumentingestion,retrievalindexing,andcontextprovisiontogenerativemodels.
AsPaddleOCR’suserbasehasexpanded,sohastherangeoffeedbackandrequirements
from the community. Users have highlighted persistent needs in areas such as robust hand-
writing recognition, improved support for multi-language and rare script recognition, more
powerful document parsing for complex layouts, and advanced key information extraction.
ThesedemandsarefurtheramplifiedbythegrowingscaleanddynamismofLLMandRAG
applications,wheretheabilitytoextract,structure,andsemanticallyinterpretinformationfrom
diversedocumentsisaprerequisiteforbuildingreliable,responsive,andintelligentsystems.
Aware of these trends and our responsibility as a leading open-source platform, we remain
committedtocontinuouslyimprovingPaddleOCRtomeettheevolvingchallengesofthefield.
PaddleOCR3.0: ANewMilestoneinEnhancingTextRecognitionandDocumentParsing
In this context, we introduce PaddleOCR 3.0, a major release designed to systematically
enhancetextrecognitionaccuracyanddocumentparsingcapabilities,withaparticularfocuson
thecomplexscenariosencounteredinmodernAIapplications. PaddleOCR3.0encompasses
severalcoreinnovations. First,itpresentsthehigh-precisiontextrecognitionpipelinePP-OCRv5,
whichleveragesadvancedmodelarchitecturesandtrainingstrategiestodeliverstate-of-the-
3

PaddleOCR 1.x&2.x
• OCR
CoreCapabilities PP-OCRv1 PP-OCRv2 PP-OCRv3 PP-OCRv4
Training CLI API ONNX Runtime Prediction On-Device Deployment
Infer.py
Codebase Evaluation Inference Library Serving Web Deployment
1.Development 2.Inference 3.Deployment
PaddleOCR 3.0
• OCR • DocumentParsing • KIE
CoreCapabilities
PP-OCRv5 PP-StructureV3 PP-ChatOCRv4
+
Training CLI API High-Performance Inference On-Device Deployment
Codebase Evaluation InferenceLibrary Serving MCP Server
1.Development 2.Inference 3.Deployment
Figure2 | EvolutionfromPaddleOCR1.x&2.xtoPaddleOCR3.0. Differentcolorshavebeen
employedtodenoteareaswithnotablediscrepanciesbetweenPaddleOCR1.x&2.xand
PaddleOCR3.0.
art accuracy across printed, handwritten, and multilingual documents, while maintaining
efficiencysuitableforbothcloudandedgedeployment. Moreover,PP-OCRv5achievesunified
recognitionofSimplifiedChinese,TraditionalChinese,ChinesePinyin,English,andJapanese
withinasinglemodel. Second,PaddleOCR3.0includesPP-StructureV3,adocumentparsing
solutionthatintegrateslayoutanalysis,tablerecognition,andstructureextractioninanend-to-
endframework,enablingaccurateandscalabledocumentunderstandingforforms,invoices,
scientificliterature,andmore. Third,recognizingtheneedfordeepersemanticintegration,we
introducePP-ChatOCRv4,asystemthatcombineslightweightOCRmodelswithlargelanguage
modelstofacilitatekeyinformationextraction,context-awarequestionanswering,andflexible
document comprehension—capabilities that are essential for powering RAG pipelines and
intelligentdocumentagents. Inaddition,PaddleOCR3.0extendsitscoveragewithdedicated
solutions for specialized tasks such as seal text recognition, formula recognition, and chart
analysis,furtherexpandingitsutilityforbothresearchandindustrialusecases.
The contributions of PaddleOCR 3.0 are not limited to technical innovation; the release
continues to prioritize openness, usability, and extensibility, with a robust API ecosystem,
comprehensivemodelzoo,andactivecommunitysupport. Inthisversion,severallegacydesign
flawshavebeenrevisedtoprovidecleanerandextensibleAPIandCLI,whilemaintaininga
reasonabledegreeofbackwardcompatibility. Atthedeploymentlevel,PaddleOCR3.0hasbeen
restructuredtodeliveramorestreamlined,out-of-the-boxexperienceandimprovedintegration
capabilitieswithLLMs. BytargetingkeychallengesincomplexOCRscenariosandaligning
withthefundamentalneedsofdataconstructionforLLMsandRAGpipelines,PaddleOCR3.0
aspirestoserveasanefficient,intelligent,andopeninfrastructurefordocumentAI.Wehope
thatthisadvancementwillacceleratethedevelopmentofintelligentautomationandknowledge-
driven AI systems, foster new research and application frontiers at the intersection of vision
4

and language, and promote document processing toward higher levels of intelligence and
automation.
2. Core Capabilities
PaddleOCR3.0comprisesthreecorecapabilities: PP-OCRv5,PP-StructureV3andPP-ChatOCRv4.
Thissectionelaboratesontheproblemsaddressedbythesecapabilities, detailsofthemodel
solution,andtheirperformancemetrics.
2.1. PP-OCRv5
PP-OCRv5isahigh-precisionandlightweightOCRsystemdesignedtoperformeffectivelyina
widerangeofscenarios. Itsupportsadiverserangeofscriptswithinasinglemodel,including
Simplified Chinese, Traditional Chinese, Chinese Pinyin, English, and Japanese. To address
thediversehardwareenvironmentsandvaryingrequirementsforinferencespeed,PP-OCRv5
offerstwodistinctmodelvariants: aserverversionandamobileversion. Theserverversionis
specificallyoptimizedforsystemsequippedwithhardwareacceleratorssuchasGPUs,thereby
enablingacceleratedinferenceandhigherthroughput. Incontrast,themobileversionistailored
fordeploymentinCPU-onlyenvironments,withoptimizationstargetingresource-constrained
devices. Unlessotherwisespecified,allmentionsofPP-OCRv5inthispaperreferbydefaultto
theserverversion. Figure3illustratestheframeworkofPP-OCRv5,whichcomprisesfourkey
components: imagepreprocessing,textdetection,textlineorientationclassification,andtext
recognition. Thefollowingwillintroducethesefourcomponents.
N N
PP-OCRv5
Documents Recognition Results
(Image, PDF ...) (Json & Visualization)
Document Image
Orientation
Classification
Text Line
PP-OCRv5_det Orientation PP-OCRv5_rec
Classification
Text Image
• PP-HGNetV2 (server) • PP-HGNetV2(server)
Unwarping • PP-LCNetV3 (mobile) • PP-LCNetV3(mobile)
• PretrainDistillation • Lite-Neck
• PFHead • GTC-NRTR
• DSR • Multi-Scale
Preprocessing
• Data-Filter&Data-Synthesis
• LabelDataUsingERNIE 4.5
PP-OCRv5
Figure3 | PipelineofPP-OCRv5. Thepipelineincludesimagepreprocessing,textregion
detection,textlineorientationclassification,andtextrecognition,ultimatelyextractingthetext
fromimagesandoutputtingitasstructuredtextualcontent.
5

1. ImagePreprocessingModule: Theimagepreprocessingmoduleiscrucialforpreparing
theinputimagesbyenhancingtheirqualityandadjustingdistortionsororientationissues. This
processlaysasolidfoundationforaccuratetextdetectionandrecognition. PP-OCRv5includes
an optional image preprocessing module to handle image rotation and geometric distortion.
ThismoduleincludesanimageorientationclassificationmodelbasedonPP-LCNet(Cuietal.,
2021)andatextimageunwarpingmodelbuiltonUVDoc(Verhoevenetal.,2023). Userscan
choosetousethesefeaturesbasedontheirapplicationscenarios.
2. TextDetectionModel: ThePP-OCRv5textdetectionmodelenhancesitspredecessor,PP-
OCRv4,throughoptimizationsinthreekeyaspects: networkarchitecture,distillationstrategy,
and data augmentation. Firstly, PP-OCRv5 adopts the more advanced PP-HGNetV21 as its
backbonenetwork,replacingthepreviousPP-HGNet. Moreover,PP-OCRv5enhancesmodel
robustnessthroughknowledgedistillation,utilizingavisualencoderfromtheadvancedGOT-
OCR2.0 (Wei et al., 2024) as the teacher model to transfer knowledge by aligning feature
representationswiththePP-HGNetV2student. Finally,PP-OCRv5detectionmodelenhances
textdetectionperformancebyincorporatingadvanceddataaugmentationtechniques,including
hardcaseminingviaERNIE-4.5-VL-424B-A47Bcomparisonandtextline-basedmultilingual
strategies(randomsynthesis,rotation,blurring,geometrictransformations). Notably,PP-OCRv5
detectionmodelretainseffectivestrategiesfromPP-OCRv4,suchasthePFHead(ParallelFusion
Head)architectureandtheDSR(DynamicScale-awareRefinement)trainingstrategy. Overall,
PP-OCRv5improvesthemodel’sabilitytogeneralizeacrossdiversedatasets,leadingtomore
accurateandreliabletextdetectioninreal-worldscenarios.
3. Text Line Orientation Classification Model: In PP-OCRv5, the text line orientation
classification model is primarily responsible for determining and correcting the orientation
of detected text lines. When the input text lines are misoriented (e.g., inverted or rotated),
thismodelcanautomaticallyidentifyandrectifytheirdirectiontoensurethattheyareinthe
standardreadableorientation. Thisstepguaranteesthatthesubsequenttextrecognitionmodel
receivesacorrectlyorientedtextline,therebyimprovingtheoverallaccuracyandrobustnessof
theOCRsystem.
4. Text Recognition Model: The PP-OCRv5 recognition model employs a dual-branch
architecturewithPP-HGNetV2asthebackbone: onebranch(GTC-NRTR)usesattention-based
trainingtoenhancesequencemodeling(Huetal.,2020),whiletheother(SVTR-HGNet)focuses
onefficientinferencewithCTCloss. Duringtraining,theGTC-NRTRbranchguidestheSVTR-
HGNet branch (Du et al., 2022), but only the lightweight SVTR-HGNet branch is used for
prediction,ensuringbothaccuracyandspeed(Lietal.,2022c). Fordataconstruction,PP-OCRv5
combinestraditionalmodelswiththeERNIE-4.5-VL-424B-A47Btoautomaticallyannotateand
filterhigh-qualityhandwrittensamples,includingrarecharactersgeneratedthroughsynthesis.
Additionally,large-scalelabeleddataisobtainedfromdocumentslikePDFsande-booksusing
automatedparsingandeditdistancefiltering. Thesedataconstructionstrategiesalsoprovidea
soliddatafoundationfortheoverallperformanceimprovementofPP-OCRv5.
Accordingly,thecorecontributionsofPP-OCRv5areasfollows:
1. UnifiedMultilingualModeling: PP-OCRv5achievesunifiedrecognitionofSimplified
Chinese, Traditional Chinese, Chinese Pinyin, English, and Japanese within a single model.
Throughaninnovativeunifiedarchitecturedesign,themodelmaintainsacompactsizeunder
100 MB. This resolves efficiency bottlenecks caused by integrating multiple models in mul-
tilingual scenarios, significantly simplifying industrial deployment processes. An example
1https://github.com/PaddlePaddle/PaddleClas/blob/release/2.6/docs/en/models/PP-HGNetV2
_en.md
6

illustratingPP-OCRv5’smultilingualrecognitionperformanceisshowninFigure4.
Figure4 | Multilingualrecognitionexample.
2. RobustRecognitionofComplexHandwriting: Toaddressthedemandsofkeyapplication
domains such as examination grading in education, bill recognition in finance, and contract
entryinthelegalsector,PP-OCRv5hassignificantlyenhanceditscapabilityinhandwrittentext
recognition. Experimentalresultsdemonstratethat,comparedtopreviousmodels,PP-OCRv5
reducestherecognitionerrorrateby26%ontasksinvolvingnon-standardhandwritingforms,
includingbothChineseandEnglishhandwrittentexts. Figure5illustratestheperformanceof
PP-OCRv5inhandwrittentextrecognition.
Figure5 | HandwrittenChinesecharacters(left)andhandwrittenEnglishtext(right).
3. RobustRecognitionofHistoricalTextsandUncommonCharacters: Incomplexandnon-
standardwritingscenariossuchasChineseancienttextsandrareChinesecharacters,PP-OCRv5
significantlyimprovestextrecognitionaccuracythroughoptimizationofnetworkarchitecture
and systematic construction of diverse, high-quality datasets, effectively meeting the high-
precisiontextrecognitionrequirementsacrossvariousdomains. Therecognitionperformancein
complexscenariosisshowninFigure6.
We evaluated the OCR capabilities across 17 different scenarios, including handwritten
Chinese, handwritten English, printed Chinese, printed English, Chinese Pinyin, Japanese,
Chineseancienttexts,traditionalChinese,common,blurred,rotated,Greekcharacters,emojis,
tables, artistic fonts, special symbols, and deformed scenes. These diverse scenarios allow
us to comprehensively assess the performance and adaptability of the system. Based on the
OmniDocBenchOCRtextevaluationstandards,weconductedextensivetestingonmainstream
OCR methods and multimodal large models. Figure 7 presents the evaluation results, using
1-editdistanceasthemetric,andliststheaveragemetricsacrossallscenariosaswellasspecific
performancemetricforkeyscenarios,includinghandwrittenandprintedChineseandEnglish,
ChinesePinyin,andChineseancienttexts.
TheresultsindicatethatthelightweightPP-OCRv5ranksfirstintermsoftheaverage1-edit
7

Figure6 | VerticalChineseancientbooktext(left)andrareChinesecharacter(right).
Figure7 | TextOCRevaluation. Theterm"1-EditDist"refersto1−EditDistance,ahighervalue
ofthismetricindicatessuperiorperformance.
distance across all scenarios, surpassing all multimodal large models such as GOT-OCR2.0-
0.5B(Weietal.,2024),RolmOCR-7B(AI,2025),Qwen2.5-VL-72B(Yangetal.,2024),InternVL3-
78B (Chen et al., 2024), Gemini 2.5 pro 06052, and GPT-4o3. In Chinese scenarios, whether
handwrittenorprinted,PP-OCRv5significantlyoutperformsothermethods. Althoughslightly
inferiortomultimodalsolutionsinhandwrittenEnglishrecognition,itisnoteworthythatour
modelhasonly0.07Bparameters. IntheChinesePinyinandChineseancienttextscenarios,
PP-OCRv5 has achieved significant advantages. These results demonstrate that lightweight
modelsspecificallydesignedforOCRtaskscanmatchorevenexceedtheaccuracyoflarge-scale
multimodalmodels. Simultaneously,theyoffersubstantiallyreducedcomputationalandstor-
agerequirements,significantlyenhancinginferenceefficiencyanddeploymentflexibility,and
therebydeliveringcriticaladvantagesforindustrialapplicationsandmobiledevicedeployment.
2https://deepmind.google/models/gemini/pro/
3https://openai.com/index/hello-gpt-4o/
8

2.2. PP-StructureV3
PP-StructureV3isamulti-modelpipelinesystemdevelopedfordocumentimageparsingtasks,
itcanaccuratelyandefficientlyconvertdocumentimagesorPDFfilesintostructuredJSONfiles
andMarkdownfiles. AsillustratedinthealgorithmframeworkinFigure8,thesystemprimarily
consistsoffivemodules: preprocessing,OCR,layoutanalysis,documentitemrecognition,and
postprocessing.
N N
PP-StructureV3
Documents Markdown Recognition Results
(Image, PDF ...) (Json& Visualization)
Table Recognition
PP-OCRv5
Reading
Document Image
Orientation OCR Order
Formula Recognition
Classification Recovering
Text Image Chart Parsing Layout
Unwarping LayoutDetection Recovering
Preprocessing RegionDetection Seal Recognition Postprocessing
PP-StructureV3 Layout Analysis DocItems Recognition
Figure8 | PipelineofPP-StructureV3. ThepipelineincludesPreprocessing,OCRv5,Layout
AnalysisandDocumentItemsRecognitionandPostprocessing. Iteffectivelyparsescontent
fromimagesandoutputsitasstructureddata.
1. Preprocessing: SimilartoPP-OCRv5(seeSection2.1),thismodulecomprisesadocument
imageorientationclassificationmodelbasedonPP-LCNetandatextimageunwarpingmodel
basedonUVDoc. Itisprimarilydesignedtoaddressissuesrelatedtolow-qualitydocument
images,suchasrotationanddistortion.
2. OCR:ThismoduleemploysPP-OCRv5(seeSection2.1)withpreprocessingdisabledto
detect and recognize all textual content within document images. Compared to PP-OCRv4,
PP-OCRv5achievessignificantperformanceimprovementsviaoptimizationsinnetworkarchi-
tecture,trainingstrategies(suchasknowledgedistillation),andenhancementstothetraining
dataset. Notably, it demonstrates substantial improvements in detection and recognition for
challengingscenarios,includingverticaltextlayouts,handwrittentext,andrareChinesecharac-
ters.
3. LayoutAnalysis: Thismoduleincorporatestwomodels: alayoutdetectionmodelandare-
giondetectionmodel. Thelayoutdetectionmodel,PP-DocLayout-plus,isanoptimizedversion
ofthePP-DocLayout(Sunetal.,2025). Itsignificantlyenhanceslayoutdetectionperformancefor
complexdocuments,suchasmulti-columnmagazinesandnewspapers,reportswithmultiple
tables, exams, handwritten documents, Japanese and vertically oriented layouts documents.
Thenewlyproposedlayoutregiondetectionmodeladdressestheproblemofmultiplearticles
appearingonasinglelayoutpage. Forexample,asinglenewspaperpageoftencontainsseveral
9

Edit↓
MethodType Methods
EN ZH
PP-StructureV3 0.145 0.206
|     | MinerU-1.3.11(Wangetal.,2024) | 0.166 0.310 |
| --- | ----------------------------- | ----------- |
|     | MinerU-0.9.3(Wangetal.,2024)  | 0.150 0.357 |
Mathpix1
0.191 0.365
| PipelineTools | Pix2Text-1.1.2.3(breezedeus,2022)         | 0.320 0.528 |
| ------------- | ----------------------------------------- | ----------- |
|               | Marker-1.2.3(Paruchuri,2023)              | 0.336 0.556 |
|               | Unstructured-0.17.2(Unstructured-IO,2022) | 0.586 0.716 |
|               | OpenParse-0.7.0(Filimoa,2024)             | 0.646 0.814 |
|               | Docling-2.14.0(DoclingTeam,2024)          | 0.589 0.909 |
|               | GOT-OCR2.0(Weietal.,2024)                 | 0.287 0.411 |
MistralOCR2 0.268 0.439
| ExpertVLMs                                     | OLMOCR-sglang(Poznanskietal.,2025) | 0.326 0.469 |
| ---------------------------------------------- | ---------------------------------- | ----------- |
| SmolDocling-256M_transformer(Nassaretal.,2025) |                                    | 0.493 0.816 |
|                                                | Nougat(Blecheretal.,2023)          | 0.452 0.973 |
Gemini2.5-Pro3
0.148 0.212
Gemini2.0-flash4
0.191 0.264
| GeneralVLMs | Qwen2.5-VL-72B(Yangetal.,2024) | 0.214 0.261 |
| ----------- | ------------------------------ | ----------- |
GPT-4o5 0.233 0.399
|     | InternVL2-76B(Chenetal.,2024) | 0.440 0.443 |
| --- | ----------------------------- | ----------- |
1 https://mathpix.com/
2 https://mistral.ai/
3
https://deepmind.google/models/gemini/pro/
4 https://deepmind.google/models/gemini/flash/
5 https://openai.com/index/hello-gpt-4o/
Table1 | ComprehensiveevaluationofdocumentparsingmethodsonOmniDocBench.
distinctarticles. Usingonlythelayoutregiondetectionmodelmakesitchallengingtocorrectly
associateelementswiththeirrespectivearticles,leadingtoerrorsinreadingorderrecovery. By
introducing the layout region detection model, elements can be accurately assigned to their
correspondingarticles.
4. DocumentItemsRecognition: Basedonpredictionsfromthelayoutdetectionmodels,
thecontentofeachpageelementisrecognizedusingappropriatemethods,includingthetable
recognitionsolutionPP-TableMagic,theformularecognitionmodelPP-FormulaNet_plus,the
chartparsingmodelPP-Chart2Table,andsealrecognitionwithPP-OCRv4_seal.
• TableRecognition: PP-TableMagicisacomprehensivetablerecognitionsystemcomposed
ofseveralspecializedmodels. Itincludesatableorientationclassificationmodelanda
frame type classification model, which determine the rotation and framing style of the
table,respectively,guidingtheselectionoftheappropriaterecognitionmethod. Thecell
detectionmodel,basedonobjectdetectionalgorithms,accuratelylocatesindividualtable
cells. Additionally,thestructurerecognitionmodeloutputsthetable’sstructureinHTML
format.
• FormulaRecognition: ThismodelisanenhancedversionofPP-FormulaNet(Liuetal.,
2025), capableofrecognizingimagescontainingformulascroppedfromfulldocument
10

images and generating the corresponding LaTeX code. To address the recognition of
complex multi-line formulas, the token length was increased to 2560, and the training
datasetwasexpandedtoincludemorecomplexformulas. Additionally,tohandleformulas
containingChinesecharacters,alargevolumeofrelevantdatawasminedfortraining.
• Chart Parsing: PP-Chart2Table is a lightweight, end-to-end vision-language model de-
signedtoaccuratelyextractdatafromvarioustypesofchartimages,suchashistograms,
linecharts,andpiecharts,andconverttheextractedinformationintotablesrepresented
in markdown format. It genuinely understands and retrieves chart data through an
innovative Shuffled Chart Data Retrieval task and meticulous token masking. Its per-
formance is further boosted by a sophisticated data synthesis pipeline that generates
diverse,high-qualitytrainingdatausingRAGwithhigh-qualityseedsandLLMpersona
design. A two-stage LLM distillation process, leveraging large volumes of unlabeled
out-of-distribution(OOD)data,enhancesthemodel’sadaptabilityandgeneralizationto
real-worldscenarios.
• SealRecognition: PP-OCRv4_sealisasystemspecificallytailoredfortherecognitionof
oval,round,andothertypesofseals. Itincorporatesacurvedtextdetectionmodel,which
canaccuratelydetectandrectifybenttext,aswellasageneral-purposetextrecognition
model.
5. Post-processingModule: Uponcompletionoftheabovesteps,thepositionsandcorre-
spondingcontentofeachelementinthedocumentareobtained. Thepost-processingmodule
then reconstructs the relationships among elements, such as linking figures and tables with
theircaptionsandrecoveringthecorrectreadingorder. PP-StructureV3improvesupontheX-Y
Cut (Ha et al., 1995), significantly enhancing the reconstruction of reading order in complex
layouts,includingmagazines,newspapers,andverticallytypesetdocuments.
ToevaluatetheperformanceofPP-StructureV3,weconductedexperimentsusingtheOm-
niDocBench benchmark, with the results presented in Table 1. As shown in the table, PP-
StructureV3demonstratesexceptionalperformanceinChineseandEnglishdocumentparsing,
establishingitselfasthecurrentSOTA.Itnotonlysignificantlyoutperformsotherpipeline-based
tools,butalsoshowsstrongcompetitivenesswhencomparedtothemostpopularexpertVLMs
andgeneralVLMs.
2.3. PP-ChatOCRv4
PP-ChatOCRv4 is an advanced key information extraction solution for document images,
leveragingLLMs,VLMs,andOCRtechnologiestoenablerobustkeyinformationextractionin
challengingscenariossuchascomplexlayouts,multi-pagePDFs,rarecharacters,intricatetable
structures,anddocumentscontainingseals. AsillustratedinFigure9,theoverallworkflowofPP-
ChatOCRv4comprisesthefollowingcomponents: thelayoutanalysismodulePP-Structure(Li
etal.,2022a),thevectorretrievalmodule,thelargelanguagemodelERNIE4.5,thedocument-
orientedvision-languagemodelPP-DocBee2(Nietal.,2025),andtheresultfusionmodule.
1. PP-Structure: PP-Structureservesasthedocumentimageparsingmodule. Itisbuiltupon
multiple specialized models, including layout detection, text line detection, text recognition,
and table structure recognition models. By leveraging these models, PP-Structure is able to
parse various elements from document images, thereby generating a structured, text-based
representationofthedocumentcontent.
2. Vector Retrieval Module: A feature vector database is constructed using the textual
contentparsedfromdocumentimages. Duringkeyinformationextraction,RAGtechnology
11

• 陈志昂
• 企业法人是谁？
• No. 103, DonglianStreet, CangqianSub-
• What is the company’s address? district, YuhangDistrict, Hangzhou City,
Zhejiang Province
• 该公司去年净利润多少，毛利率多少？
• 1.77亿人民币，20.3%
• What is the company’s phone number?
• 400-330-82824
• ……
• ……
N
PP-DocBee2
Vector Prompt
PP-Structure
Documents Retrieval Engineering
Image, PDF, ...
noisuF
tluseR
QuestionsList AnswersList
ERNIE4.5
Figure9 | PipelineofPP-ChatOCRv4.
is initially employed to efficiently identify and extract critical information from lengthy and
redundanttexts. ByleveragingRAG,theefficiencyandaccuracyofinformationretrievalare
significantlyenhanced.
3. LargeLanguageModel: Theframeworksupportsanylargelanguagemodel(LLM);for
example,wecurrentlyuseERNIE-4.5-300B-A47B,thelatestLLMreleasedbyBaidu,toextract
information based on carefully designed prompts. These prompts are crafted to seamlessly
integrateretrievedtextualinformationwithuserqueries,therebyenhancingboththeefficiency
andaccuracyoftheresults.
4. PP-DocBee2: The PP-DocBee2 is a novel multimodal large language model with 3
billionparametersdesignedforend-to-enddocumentimageunderstandingdevelopedbyus.
Itiscapableofdirectlyextractingtext-basedanswersfromdocumentimagesusingprompts
constructedfromthegivenquestions.
5. ResultFusion: Extractionresultsfrombothtext-basedandimage-basedapproachesare
fusedtoproducethefinaloutput.
To evaluatethe performance of PP-ChatOCRv4 and other methods, we designedan end-
to-endevaluationpipelineusingacustommulti-scenariobenchmarkdatasetcomprising638
documentimages. Theseimagesspanawiderangeofscenarios, includingfinancialreports,
researchpapers,contracts,manuals,regulations,aswellashumanitiesandsciencepapers. Each
documentimageisaccompaniedbyseveralquestionsandcorrespondinganswers,resultingin
atotalof1,196question-answerpairs. TheresultsarepresentedinTable2.
12

|     |     | Methods        | Recall@1 |     |     |
| --- | --- | -------------- | -------- | --- | --- |
|     |     | GPT-4o         | 63.47%   |     |     |
|     |     | PP-ChatOCRv3   | 70.08%   |     |     |
|     |     | Qwen2.5-VL-72B | 80.26%   |     |     |
|     |     | PP-ChatOCRv4   | 85.55%   |     |     |
Table2 | Comprehensiveevaluationofvarioussolutionsonacustommulti-scenariobenchmark:
overallrecall@1performancebasedongroundtruthcomparison.
| 3. Codebase | Architecture | Design |     |     |     |
| ----------- | ------------ | ------ | --- | --- | --- |
3.1. OverallArchitecture
TheoverallarchitectureofthePaddleOCR3.0codebaseisillustratedinFigure10. Atitsfoun-
dation, PaddleOCR 3.0 is built upon the PaddlePaddle framework (Ma et al., 2019), which
incorporatesaneuralnetworkcompilerforperformanceoptimization,suppliesahighlyextensi-
bleintermediaterepresentation(IR),andensuresbroadhardwarecompatibility. Buildingonthis
foundation,PaddleOCR3.0isstructuredaroundtwocorecomponents: amodeltrainingtoolkit
and an inference library. The inference library offers flexible integration paths that naturally
extendtodeployment. ThedeploymentcapabilitieswillbeintroducedinSection4.
| Model Training Toolkit                     |     |     | Inference Library |     | Deployment |
| ------------------------------------------ | --- | --- | ----------------- | --- | ---------- |
| Train, evaluate, or export the model with  |     |     | Interface Layer   |     |            |
ONLY ONE command
|     |     |     | Backward-Compatible API | Well-Structured CLI        |     |
| --- | --- | --- | ----------------------- | -------------------------- | --- |
|     |     |     | PaddleOCR(lang="en")    | paddleocr ocr -i input.png |     |
# Single-GPU Model Training
| python tools/train.py \ |     |     | ocr.ocr(...) | paddleocr text_detection ...  |     |
| ----------------------- | --- | --- | ------------ | ----------------------------- | --- |
    -c PP-OCRv5_server_det.yaml
Wrapper Layer
# Multi-GPU Data Parallel Model Training
python -m paddle.distributed.launch --gpus '0,1,2,3' \
|     |     |     | Model Wrappers | Pipeline Wrappers |     |
| --- | --- | --- | -------------- | ----------------- | --- |
    tools/train.py \
    -c PP-OCRv5_server_det.yaml TextDetection PaddleOCR Serving
|     |     |     | TextRecognition | PPStructureV3  |     |
| --- | --- | --- | --------------- | -------------- | --- |
|     |     |     | LayoutDetection | PPChatOCRv4Doc |     |
# Model Evaluation
python tools/eval.py \
Foundation Layer OOee nnpp --lloo DDyy eemm vviiee ccnn eet  t
    -c PP-OCRv5/PP-OCRv5_server_det.yml DD
🚀 Inference Optimization
# Model Export
| python tools/export_model.py \ |     |     |     | 📦 Model Deployment |     |
| ------------------------------ | --- | --- | --- | ------------------ | --- |
    -c PP-OCRv5/PP-OCRv5_server_det.yml
MCP Server
|     |          | 🛠 Neural Network Compiler                       | 🔧 Highly Extensible IR |     | 💻 Rich Hardware Support |
| --- | -------- | ----------------------------------------------- | ---------------------- | --- | ----------------------- |
|     | Figure10 | | OverallArchitectureofthePaddleOCR3.0Codebase. |                        |     |                         |
Thetrainingtoolkitprovidesacomprehensivesuiteofutilitiesthatsupportthecomplete
trainingpipelineforvariousmodels,includingtextdetectionmodels,textrecognitionmodels,
etc. It also facilitates the conversion of trained models from dynamic graph format to static
graphformat,therebyenhancingtheirsuitabilityforinferenceanddeploymentinproduction
environments. UserscanexecutePythonscriptswithasinglecommandtoperformtaskssuch
asmodeltraining,evaluation,andexport. Additionally,variousparameterscanbeconfigured
tomeetdifferentrequirements,suchasspecifyingthepathtoapre-trainedmodelorusinga
customdatasetdirectory.
Complementingthis,theinferencelibraryisdesignedtobelightweightandhighlyefficient.
13

It supports loading both officially released inference models and custom models trained by
users. Thelibraryenablesinferenceacrosseightend-to-endmodelpipelinesandcanbereadily
integratedintoreal-worldapplications. Wewillelaboratethedesignoftheinferencelibraryin
thenextsubsection. Theinferencelibraryservesasthefoundationfordownstreamdeployment
capabilities,includinghigh-performanceinferenceacrossvariousframeworks,deployingthe
modelpipelineasaservice,deployingittomobiledevices,andrunningitviaaModelContext
Protocol(MCP)server.
3.2. InferenceLibraryDesign
Inthissubsection,wepresenttherationalebehindthedesignandstructuralorganizationofthe
PaddleOCR3.0inferencelibrary.
LetusstartwiththedefectsoftheinferencelibraryinPaddleOCR2.x:
• AllparametersofthePaddleOCR2.xCLIexistinthesamenamespace. Thisisnotexten-
sible,aseachnewfeaturerequiredmanuallyaddingmoreargumentstoanincreasingly
bloatedglobalparameterlist,makingitdifficulttomaintainandscale.
• In PaddleOCR 2.x, the parameters are only configurable through function arguments.
Suchanapproachhindersreproducibilityandportability,especiallyinscenarioswhere
configurationsneedtobesharedorversion-controlled.
• PaddleOCR 2.x lacks clear separation of concerns—the boundary between the model
developmenttoolkit(primarilydesignedfortraining)andtheinferencelibrarywasnot
clearly defined. Instead, the inference library was built directly on top of the model
developmenttoolkitinferencescripts,whichintroducedtwoentrypointsfortheinference
functionality,potentiallycausingconfusionforusers. Additionally,theinferencelibrary
was constructed based on assumptions about what the entry points should be, which
brokemodularityandmaintainability.
Toaddresstheseissues,weupgradedtheinferencelibraryontopofthePaddleX3.0toolkit4,
which provides extensive inference optimization and deployment features. The backward
compatibility was also considered, which minimizes migration effort for users transitioning
from PaddleOCR 2.x. The new inference library consists of three layers, as illustrated in
Figure10.
• InterfaceLayer: ThelibraryoffersbothaPythonAPIandaCLIforuserinteraction. In
PaddleOCR3.0,allOCRtasksareaccessedthroughaconsistentandunifiedPythonAPI.To
facilitateasmoothtransitionforexistingusers,theAPIpreservesbackwardcompatibility
for key methods and parameters. The CLI has been completely redesigned compared
toPaddleOCR2.x,introducingsubcommandsthatclearlydistinguishbetweendifferent
tasksandtherebyprovidingacleaner,moreintuitiveuserexperience.
• Wrapper Layer: This layer offers Pythonic wrappers for core PaddleX components, in-
cluding models and pipelines. These wrappers deliver unified interfaces and flexible
configuration management. In addition to maintaining the backward compatibility in
theargument-basedapproachpreviouslypreferredinPaddleOCR2.x,thePaddleX-style
configurationfile-basedapproachisalsosupported, whichallowsconfigurationstobe
storedandreusedinaportableandreproduciblemanner.
4https://github.com/PaddlePaddle/PaddleX/tree/release/3.0
14

• FoundationLayer: AtthefoundationliesthePaddleX3.0toolkit,whichformsthecore
of PaddleOCR 3.0. It offers powerful features for inference optimization and model
deployment,whicharefullyintegratedintoPaddleOCR3.0. Transferringthebasisfrom
PaddleOCRscriptstoPaddleXensurestheseparationofrolesofthemodeltrainingtoolkit
and the inference library, eliminating redundant entry points and clarifying functional
boundaries. Thisdecouplingallowseachcomponenttoevolveindependently,reduces
userconfusion,andlaysthefoundationforamorerobustandmaintainablesystemdesign.
Thislayeredarchitectureensuresthathigher-levelcomponentsdependonlyonlower-level
abstractions,promotingloosecoupling,modularity,andeaseofmaintenance.
4. Deployment
An overview of the deployment capabilities of PaddleOCR 3.0 is depicted in Figure 11. To
supportawiderangeofapplicationscenarios,PaddleOCR3.0offersflexibleandcomprehensive
deploymentoptions,includinghigh-performanceinference,serving,andon-devicedeployment.
Inreal-worldproductionenvironments,OCR-relatedsystemsareoftensubjecttoconstraints
beyond recognition accuracy, such as latency, throughput, and hardware compatibility. Pad-
dleOCRaddressestheserequirementsbyprovidingconfigurabledeploymenttoolsthatsimplify
integrationacrossvariousplatforms. Inaddition,tofacilitateintegrationwithLLMapplications,
PaddleOCRprovidesanMCPserver,whichallowsuserstoleveragehigh-performanceinference
pipelinesorpipelineservers.
Figure11 | OverviewofthedeploymentcapabilitiesofPaddleOCR3.0. PaddleOCR3.0
provideshigh-performanceinference,serving,andon-devicedeploymentcapabilities.
Additionally,itenablesuserstoeasilydeployanMCPserverbasedonPaddleOCR.
4.1. High-PerformanceInference
PaddleOCR3.0providesthehigh-performanceinferencefeaturethatenablesuserstooptimize
runtime performance without the need to manually tune low-level configurations. High-
performance inference provides notable acceleration for some key models. For instance, on
15

NVIDIATeslaT4devices,enablinghigh-performanceinferencereducesthesingle-modelinfer-
encelatencyofPP-OCRv5_mobile_recby73.1%andthatofPP-OCRv5_mobile_detby40.4%.
ThekeyfeaturesofPaddleOCR3.0’shigh-performanceinferencecapabilityinclude:
• Automaticselectionofappropriateinferencebackendsbasedontheruntimeenvironment
andmodelcharacteristics,includingsupportforPaddleInference,OpenVINO(IntelCor-
poration,2018),ONNXRuntime(MicrosoftCorporation,2018),andTensorRT(NVIDIA
Corporation,2017).
• Built-inoptimizationstrategiessuchasmulti-threadingandFP16inferencetobetterutilize
hardwareresources.
• On-demandmodelconversionfromPaddlePaddlestaticgraphstoONNXformattoenable
accelerationoncompatibleinferenceengines.
Userscaneasilyachieveinferenceaccelerationbyenablingtheenable_hpiswitch,whileall
underlyingoptimizationdetailsaremanagedbyPaddleOCR.Foradvancedneeds,PaddleOCR
alsosupportsfine-grainedtuningofhigh-performanceinferenceconfigurationsinpipelinesby
passingPython/commandlineparametersormodifyingconfigurationfiles.
4.2. Serving
PaddleOCR 3.0 supports pipeline serving for building scalable and production-ready OCR-
relatedservices. Twosolutionsareprovided:
• BasicServing: AlightweightsolutionbasedonFastAPI(Ramírez,2018)withminimal
setup, suitable for rapid validation and scenarios with low concurrency requirements.
Forthissolution,userscanrunanypipelineasaservicewithasinglecommandviathe
CLI. For the client-side code, PaddleOCR 3.0 provides rich calling examples in seven
programminglanguages: Python,C++,Java,Go,C#,Node.js,andPHP.Userscanreferto
theseexamplestoquicklyintegratetheservicecapabilitiesintotheirownapplications.
• High-StabilityServing: AmorerobustoptionbuiltonNVIDIATritonInferenceServer(NVIDIA
Corporation,2018),whichsupportsmoreadvanceddeploymentconfigurations. Thissolu-
tionissuitableforscenarioswithhigherrequirementsforstabilityandperformance. For
example,theservercanbeconfiguredtorunmultipleinstancesacrossmultipleGPUsto
fullyutilizetheavailablecomputingresources.
Both solutions share similar interfaces. Users can start with the basic solution for rapid
validation,andthendecidewhethertoadoptthemorecomplexhigh-stabilitysolutionaccording
totheirneeds,usuallywithoutsignificantmigrationcosts.
4.3. On-DeviceDeployment
Tosupportthedeploymentonresource-constraineddevices,PaddleOCR3.0enablesdeployment
ofPP-OCRmodelsonmobileplatforms. Itprovidessupportingtoolsanddocumentationfor
modeloptimizationandintegrationwiththePaddle-Lite5,runtime,makingitfeasibletorun
OCRtasksefficientlyonmobiledevices.
5https://github.com/PaddlePaddle/Paddle-Lite
16

4.4. MCPServer
PaddleOCR3.0providesalightweightMCPserver,enablingsmoothintegrationofPaddleOCR’s
corecapabilitiesintoanyMCP-compatiblehost. BoththeOCRandPP-StructureV3pipelinesare
currentlyaccessibleastoolsviatheMCPserver.
BuiltontopofthePaddleOCRinferencelibrary,theMCPserversupportsvariousinference
anddeploymentmethodsprovidedbyPaddleOCR.Atpresent,itcanoperateinoneofthree
workingmodes:
• Local: Runs the PaddleOCR pipeline directly on the local machine using the installed
Python library. This mode is suitable for offline usage and situations with strict data
privacy requirements. High-performance inference can be activated to accelerate the
inferenceprocess.
• AIStudio: UtilizescloudserviceshostedbythePaddlePaddleAIStudiocommunity(Pad-
dlePaddle Team, 2019). This mode is ideal for quickly trying out features, validating
solutions,andforno-codedevelopmentscenarios.
• Self-Hosted: Connectstoauser-hostedPaddleOCRservice. Thismodeofferstheadvan-
tagesofpipelineservingandhighflexibility,makingitwell-suitedforscenariosrequiring
customserviceconfigurations.
Regardlessoftheselectedworkingmode,settingupthePaddleOCRMCPserverisstraight-
forward for users. Example configuration files are included in the appendix 5 for reference.
Additionally,thePaddleOCRMCPserversupportsbothstdioandStreamableHTTPtransport
mechanisms,offeringflexibilityforawiderangeofdeploymentscenarios. Withitsadaptable
architectureandsupportformultipledeploymentmodes,thePaddleOCRMCPservercaneffec-
tivelyaddressdiversereal-worldapplicationneeds,deliveringrobustandscalablesolutionsfor
bothindividualdevelopersandenterpriseusers.
5. Conclusion
PaddleOCR has been dedicated to the field of OCR and document parsing for many years,
aimingtoprovidemorevaluabletechnicalsolutions. PaddleOCR3.0isamilestoneupgrade,
withtechnologieslikePP-OCRv5,PP-StructureV3,andPP-ChatOCRv4settoplayasignificant
roleintheeraoflarge-scalemodels. Movingforward,wewillcontinuetoexpandourmodels,
includingtheupcomingreleaseofmultilingualtextrecognitionmodels,multimodalOCR,and
documentparsingmodels. IfyoufindPaddleOCR3.0usefulorwishtouseitinyourprojects,
pleasekindlycitethistechnicalreport.
References
J.Achiam,S.Adler,S.Agarwal,L.Ahmad,I.Akkaya,F.L.Aleman,D.Almeida,J.Altenschmidt,
S.Altman,S.Anadkat,etal. Gpt-4technicalreport. arXivpreprintarXiv:2303.08774,2023.
R.AI. Rolmocr: Afaster,lighteropensourceocrmodel,2025.
Baidu-ERNIE-Team. Ernie4.5technicalreport,2025.
L.Blecher,G.Cucurull,T.Scialom,andR.Stojnic. Nougat: Neuralopticalunderstandingfor
academicdocuments,2023.
17

breezedeus. Pix2text. https://github.com/breezedeus/Pix2Text, 2022. Accessed:
2025-06-23.
R. Casey and E. Lecolinet. A survey of methods and strategies in character segmentation.
IEEE Transactions on Pattern Analysis and Machine Intelligence, 18(7):690–706, 1996. doi:
10.1109/34.506792.
Z.Chen,W.Wang,Y.Cao,Y.Liu,Z.Gao,E.Cui,J.Zhu,S.Ye,H.Tian,Z.Liu,etal. Expanding
performanceboundariesofopen-sourcemultimodalmodelswithmodel,data,andtest-time
scaling. arXivpreprintarXiv:2412.05271,2024.
C. Cui, T. Gao, S. Wei, Y. Du, R. Guo, S. Dong, B. Lu, Y. Zhou, X. Lv, Q. Liu, X. Hu, D. Yu,
and Y. Ma. Pp-lcnet: A lightweight cpu convolutional neural network, 2021. URL https:
//arxiv.org/abs/2109.15099.
Docling Team. Docling. https://github.com/docling-project/docling, 2024. Ac-
cessed: 2025-06-23.
Y. Du, C. Li, R. Guo, X. Yin, W. Liu, J. Zhou, Y. Bai, Z. Yu, Y. Yang, Q. Dang, et al. Pp-ocr: A
practicalultralightweightocrsystem. arXivpreprintarXiv:2009.09941,2020.
Y.Du,C.Li,R.Guo,C.Cui,W.Liu,J.Zhou,B.Lu,Y.Yang,Q.Liu,X.Hu,etal. Pp-ocrv2: Bagof
tricksforultralightweightocrsystem. arXivpreprintarXiv:2109.03144,2021.
Y.Du,Z.Chen,C.Jia,X.Yin,T.Zheng,C.Li,Y.Du,andY.-G.Jiang. Svtr: Scenetextrecognition
withasinglevisualmodel. arXivpreprintarXiv:2205.00159,2022.
Filimoa. open-parse. https://github.com/Filimoa/open-parse, 2024. Accessed:
2025-06-23.
I. J. Goodfellow, Y. Bulatov, J. Ibarz, S. Arnoud, and V. Shet. Multi-digit number recognition
from street view imagery using deep convolutional neural networks, 2014. URL https:
//arxiv.org/abs/1312.6082.
D. Guo, D. Yang, H. Zhang, J. Song, R. Zhang, R. Xu, Q. Zhu, S. Ma, P. Wang, X. Bi, et al.
Deepseek-r1: Incentivizing reasoning capability in llms via reinforcement learning. arXiv
preprintarXiv:2501.12948,2025.
J.Ha,R.M.Haralick,andI.T.Phillips. Recursivexycutusingboundingboxesofconnected
components. In Proceedings of 3rd International Conference on Document Analysis and
Recognition,volume2,pages952–955.IEEE,1995.
hiroisora. Umi-ocr. https://github.com/hiroi-sora/Umi-OCR,2022. Accessed: 2025-06-
23.
W.Hu,X.Cai,J.Hou,S.Yi,andZ.Lin. Gtc: Guidedtrainingofctctowardsefficientandaccu-
ratescenetextrecognition. InProceedingsoftheAAAIconferenceonartificialintelligence,
volume34,pages11005–11012,2020.
IntelCorporation. OpenVINOToolkit. https://www.intel.com/content/www/us/en/de
veloper/tools/openvino-toolkit/overview.html,2018. Accessed: 2025-06-23.
KevinHuSh. ragflow. https://github.com/infiniflow/ragflow, 2023. Accessed:
2025-06-23.
18

P. Lewis, E. Perez, A. Piktus, F. Petroni, V. Karpukhin, N. Goyal, H. Küttler, M. Lewis, W.-t.
Yih,T.Rocktäschel,etal. Retrieval-augmentedgenerationforknowledge-intensivenlptasks.
Advancesinneuralinformationprocessingsystems,33:9459–9474,2020.
C.Li,R.Guo,J.Zhou,M.An,Y.Du,L.Zhu,Y.Liu,X.Hu,andD.Yu. Pp-structurev2: Astronger
documentanalysissystem. arXivpreprintarXiv:2210.05391,2022a.
C.Li,W.Liu,R.Guo,X.Yin,K.Jiang,Y.Du,Y.Du,L.Zhu,B.Lai,X.Hu,etal. Pp-ocrv3: Moreat-
temptsfortheimprovementofultralightweightocrsystem. arXivpreprintarXiv:2206.03001,
2022b.
C.Li,W.Liu,R.Guo,X.Yin,K.Jiang,Y.Du,Y.Du,L.Zhu,B.Lai,X.Hu,etal. Pp-ocrv3: Moreat-
temptsfortheimprovementofultralightweightocrsystem. arXivpreprintarXiv:2206.03001,
2022c.
H.Liu,C.Cui,Y.Du,Y.Liu,andG.Pan. Pp-formulanet: Bridgingaccuracyandefficiencyin
advancedformularecognition. arXivpreprintarXiv:2503.18382,2025.
Y.Ma,D.Yu,T.Wu,andH.Wang. Paddlepaddle: Anopen-sourcedeeplearningplatformfrom
industrialpractice. FrontiersofDataandDomputing,1(1):105–115,2019.
MicrosoftCorporation. ONNXRuntime. https://github.com/microsoft/onnxruntime,
2018. Accessed: 2025-06-23.
S.Mori,H.Nishida,andH.Yamada. OpticalCharacterRecognition. JohnWiley&Sons,1999.
A.Nassar,A.Marafioti,M.Omenetti,M.Lysak,N.Livathinos,C.Auer,L.Morin,R.T.deLima,
Y. Kim, A. S. Gurbuz, et al. Smoldocling: An ultra-compact vision-language model for
end-to-endmulti-modaldocumentconversion. arXivpreprintarXiv:2503.11576,2025.
F.Ni,K.Huang,Y.Lu,W.Lv,G.Wang,Z.Chen,andY.Liu. Pp-docbee: Improvingmultimodal
documentunderstandingthroughabagoftricks. arXivpreprintarXiv:2503.04065,2025.
NVIDIA Corporation. TensorRT. https://developer.nvidia.com/tensorrt, 2017.
Accessed: 2025-06-23.
NVIDIACorporation. TritonInferenceServer. https://github.com/triton-inference
-server/server,2018. Accessed: 2025-06-23.
L. Ouyang, Y. Qu, H. Zhou, J. Zhu, R. Zhang, Q. Lin, B. Wang, Z. Zhao, M. Jiang, X. Zhao,
et al. Omnidocbench: Benchmarking diverse pdf document parsing with comprehensive
annotations. In Proceedings of the Computer Vision and Pattern Recognition Conference,
pages24838–24848,2025.
PaddlePaddleTeam. Aistudio. https://aistudio.baidu.com,2019. Accessed: 2025-06-23.
V. Paruchuri. Marker. https://github.com/VikParuchuri/marker, 2023. Accessed:
2025-06-23.
J.Poznanski,J.Borchardt,J.Dunkelberger,R.Huff,D.Lin,A.Rangapur,C.Wilhelm,K.Lo,and
L.Soldaini. olmocr: Unlockingtrillionsoftokensinpdfswithvisionlanguagemodels. arXiv
preprintarXiv:2502.18443,2025.
S.Ramírez. FastAPI. https://github.com/fastapi/fastapi,2018. Accessed: 2025-06-23.
19

B.Shi,X.Bai,andC.Yao. Anend-to-endtrainableneuralnetworkforimage-basedsequence
recognitionanditsapplicationtoscenetextrecognition,2015. URLhttps://arxiv.org/
abs/1507.05717.
T.Sun,C.Cui,Y.Du,andY.Liu. Pp-doclayout: Aunifieddocumentlayoutdetectionmodelto
acceleratelarge-scaledataconstruction. arXivpreprintarXiv:2503.17213,2025.
Unstructured-IO. unstructured. https://github.com/Unstructured-IO/unstructured,
2022. Accessed: 2025-06-23.
F.Verhoeven,T.Magne,andO.Sorkine-Hornung. Uvdoc: neuralgrid-baseddocumentunwarp-
ing. InSIGGRAPHAsia2023ConferencePapers,pages1–11,2023.
B. Wang, C. Xu, X. Zhao, L. Ouyang, F. Wu, Z. Zhao, R. Xu, K. Liu, Y. Qu, F. Shang, et al.
Mineru: An open-source solution for precise document content extraction. arXiv preprint
arXiv:2409.18839,2024.
H.Wei,C.Liu,J.Chen,J.Wang,L.Kong,Y.Xu,Z.Ge,L.Zhao,J.Sun,Y.Peng,etal. Generalocr
theory: Towardsocr-2.0viaaunifiedend-to-endmodel. 2024.
A. Yang, B. Yang, B. Zhang, B. Hui, B. Zheng, B. Yu, C. Li, D. Liu, F. Huang, H. Wei, H. Lin,
J.Yang,J.Tu,J.Zhang,J.Yang,J.Yang,J.Zhou,J.Lin,K.Dang,K.Lu,K.Bao,K.Yang,L.Yu,
M. Li, M. Xue, P. Zhang, Q. Zhu, R. Men, R. Lin, T. Li, T. Xia, X. Ren, X. Ren, Y. Fan, Y. Su,
Y. Zhang, Y. Wan, Y. Liu, Z. Cui, Z. Zhang, and Z. Qiu. Qwen2.5 technical report. arXiv
preprintarXiv:2412.15115,2024.
A.Yang,A.Li,B.Yang,B.Zhang,B.Hui,B.Zheng,B.Yu,C.Gao,C.Huang,C.Lv,etal. Qwen3
technicalreport. arXivpreprintarXiv:2505.09388,2025.
20

Appendix
A. Acknowledgments
Wegratefullyacknowledgeallindividualswhosupportedthisworkthroughtheirinvaluable
contributionstodataconstruction,deployment,testing,projectmaintenance,productdevelop-
ment,onlinedemocreation,andoperations. Theirdedicationandeffortshaveplayedacrucial
roleinthesuccessfuladvancementandongoingimprovementofthisproject.
| BaokuYu       | JiahuaWang   | SiyuCheng   | YiqiaoZhou  |
| ------------- | ------------ | ----------- | ----------- |
| ChangXu       | JianyingQu   | SuyinLiang  | YeHan       |
| ChaoHan       | JiaxinSui    | TaoLuo      | YongkunDu   |
| ChunliXie     | JinghuiDuan  | TianyuZheng | ZewuWu      |
| GuanzhongWang | JingsongLiu  | XiaolongMa  | ZeyuLuo     |
| HaitaoYu      | MengmengGuo  | XinLi       | ZheWang     |
| HengxinChen   | MinZhuang    | XinWang     | ZhongkaiSun |
| HongCheng     | RunlongLi    | XinranLiu   |             |
| JiahaoBai     | ShengjianGuo | YiminGao    |             |
Wewouldalsoliketoacknowledgetheinvaluablecontributionsofopen-sourcedeveloperson
GitHub,includingbutnotlimitedto@timminator,@ackinc,@Appla,@co63oc,@jk4e,andmany
otherswhoseworkhasinspiredandsupportedourproject.
Finally,weexpressoursinceregratitudetoallprojectcontributorsfortheirlong-termsupport
andvaluableinput. Theireffortshavegreatlyadvancedthedevelopmentandimprovementof
thisproject. Figure12showstheavatarsofthesecontributors,ascollectedfromthePaddleOCR
GitHubrepository.
|
Figure12 Avatarsoflong-termcontributorstothePaddleOCRproject.
21

| B.  | Usage | of command |     | and | API | details |     |     |
| --- | ----- | ---------- | --- | --- | --- | ------- | --- | --- |
TousePaddleOCR3.0,youcansimplyinstallthepaddleocrpackagefromPyPI.PaddleOCR3.0
providescommand-lineinterface(CLI)andPythonAPIforuserstouseconveniently.
B.1. RuninferencebyCLI
WeprovideconvenientCLImethodsforuserstoquicklyexperiencethecapabilitiesofPP-OCRv5,
PP-StructureV3,andPP-ChatOCRv4,asfollows:
| 1 # Run   | PP-OCRv5 |     | inference |          |     |     |     |     |
| --------- | -------- | --- | --------- | -------- | --- | --- | --- | --- |
| paddleocr |          | ocr | -i        | test.png | \   |     |     |     |
2
|     |     | --use_doc_orientation_classify |     |     |     |     |     | False \ |
| --- | --- | ------------------------------ | --- | --- | --- | --- | --- | ------- |
3
|     |     | --use_doc_unwarping |     |     |     | False | \   |     |
| --- | --- | ------------------- | --- | --- | --- | ----- | --- | --- |
4
| 5   |     | --use_textline_orientation |     |     |     |     | False |     |
| --- | --- | -------------------------- | --- | --- | --- | --- | ----- | --- |
6
| # Run | PP-StructureV3 |     |     | inference |     |     |     |     |
| ----- | -------------- | --- | --- | --------- | --- | --- | --- | --- |
7
| paddleocr |     | pp_structurev3 |     |     | -i  | test.png | \   |     |
| --------- | --- | -------------- | --- | --- | --- | -------- | --- | --- |
8
|     |     | --use_doc_orientation_classify |     |     |     |     |     | False \ |
| --- | --- | ------------------------------ | --- | --- | --- | --- | --- | ------- |
9
|     |     | --use_doc_unwarping |     |     |     | False |     |     |
| --- | --- | ------------------- | --- | --- | --- | ----- | --- | --- |
10
11
| # Get | the | Qianfan |     | API | Key at | first, | then | run PP-ChatOCRv4 |
| ----- | --- | ------- | --- | --- | ------ | ------ | ---- | ---------------- |
12
| paddleocr |     | pp_chatocrv4_doc |     |     |     | -i test.png |     | \   |
| --------- | --- | ---------------- | --- | --- | --- | ----------- | --- | --- |
13
|     |     | -k number |     | \   |     |     |     |     |
| --- | --- | --------- | --- | --- | --- | --- | --- | --- |
14
|     |     | --qianfan_api_key |     |     | your_api_key |     |     | \   |
| --- | --- | ----------------- | --- | --- | ------------ | --- | --- | --- |
15
| 16  |     | --use_doc_orientation_classify |     |     |     |       |     | False \ |
| --- | --- | ------------------------------ | --- | --- | --- | ----- | --- | ------- |
|     |     | --use_doc_unwarping            |     |     |     | False |     |         |
17
B.2. RuninferencebyPythonAPI
Wealsoprovideacleaninterfacetofacilitateusersinusingandintegratingitintotheirown
projects.
1. PP-OCRv5Example
| # Initialize |     |     | PaddleOCR |     | instance |     |     |     |
| ------------ | --- | --- | --------- | --- | -------- | --- | --- | --- |
1
| from | paddleocr |     | import |     | PaddleOCR |     |     |     |
| ---- | --------- | --- | ------ | --- | --------- | --- | --- | --- |
2
| ocr | = PaddleOCR( |     |     |     |     |     |     |     |
| --- | ------------ | --- | --- | --- | --- | --- | --- | --- |
3
| 4   | use_doc_orientation_classify=False, |     |     |     |     |     |     |     |
| --- | ----------------------------------- | --- | --- | --- | --- | --- | --- | --- |
use_doc_unwarping=False,
5
use_textline_orientation=False)
6
7
| # Run | OCR | inference |     | on  | a sample |     | image |     |
| ----- | --- | --------- | --- | --- | -------- | --- | ----- | --- |
8
| 9 result |     | = ocr.predict(input="test.png") |     |     |     |     |     |     |
| -------- | --- | ------------------------------- | --- | --- | --- | --- | --- | --- |
10
| # Visualize |     |     | the results |     | and | save | the JSON | results |
| ----------- | --- | --- | ----------- | --- | --- | ---- | -------- | ------- |
11
| for | res | in result: |     |     |     |     |     |     |
| --- | --- | ---------- | --- | --- | --- | --- | --- | --- |
12
res.print()
13
| 14  | res.save_to_img("output")  |     |     |     |     |     |     |     |
| --- | -------------------------- | --- | --- | --- | --- | --- | --- | --- |
| 15  | res.save_to_json("output") |     |     |     |     |     |     |     |
2. PP-StructureV3Example
| # Initialize |     |     | PPStructureV3 |     |     | instance |     |     |
| ------------ | --- | --- | ------------- | --- | --- | -------- | --- | --- |
1
| from | paddleocr |     | import |     | PPStructureV3 |     |     |     |
| ---- | --------- | --- | ------ | --- | ------------- | --- | --- | --- |
2
3
| 4 pipeline |                                     | = PPStructureV3( |     |     |     |     |     |     |
| ---------- | ----------------------------------- | ---------------- | --- | --- | --- | --- | --- | --- |
| 5          | use_doc_orientation_classify=False, |                  |     |     |     |     |     |     |
use_doc_unwarping=False)
6
7
| # Run | PPStructureV3 |     |     | inference |     |     |     |     |
| ----- | ------------- | --- | --- | --------- | --- | --- | --- | --- |
8
| output |     | = pipeline.predict(input="test.png") |     |     |     |     |     |     |
| ------ | --- | ------------------------------------ | --- | --- | --- | --- | --- | --- |
9
22

10
| # Visualize | the results | and save | the JSON | results |
| ----------- | ----------- | -------- | -------- | ------- |
11
| for res in | output: |     |     |     |
| ---------- | ------- | --- | --- | --- |
12
res.print()
13
res.save_to_json(save_path="output")
14
15 res.save_to_markdown(save_path="output")
3. PP-ChatOCRv4Example
| 1 from paddleocr | import | PPChatOCRv4Doc |     |     |
| ---------------- | ------ | -------------- | --- | --- |
2
| chat_bot_config | = { |     |     |     |
| --------------- | --- | --- | --- | --- |
3
"module_name": "chat_bot",
4
| 5 "model_name": | "xxx",                             |     |     |     |
| --------------- | ---------------------------------- | --- | --- | --- |
| 6 "base_url":   | "https://qianfan.baidubce.com/v2", |     |     |     |
"api_type": "openai",
7
| "api_key": | "api_key", | # your | api_key |     |
| ---------- | ---------- | ------ | ------- | --- |
8
}
9
10
| 11 retriever_config | = { |     |     |     |
| ------------------- | --- | --- | --- | --- |
"module_name": "retriever",
12
"model_name": "embedding-v1",
13
"base_url": "https://qianfan.baidubce.com/v2",
14
"api_type": "qianfan",
15
| 16 "api_key": | "api_key", | # your | api_key |     |
| ------------- | ---------- | ------ | ------- | --- |
}
17
18
| # Initialize | PPChatOCRv4Doc | instance |     |     |
| ------------ | -------------- | -------- | --- | --- |
19
| pipeline | = PPChatOCRv4Doc( |     |     |     |
| -------- | ----------------- | --- | --- | --- |
20
21 use_doc_orientation_classify=False,
22 use_doc_unwarping=False)
23
| visual_predict_res | =   | pipeline.visual_predict( |     |     |
| ------------------ | --- | ------------------------ | --- | --- |
24
input="test.png",
25
26 use_common_ocr=True,
27 use_seal_recognition=True,
use_table_recognition=True)
28
29
| mllm_predict_info | = None |     |     |     |
| ----------------- | ------ | --- | --- | --- |
30
| 31 use_mllm         | = False |     |     |     |
| ------------------- | ------- | --- | --- | --- |
| 32 visual_info_list | = []    |     |     |     |
33
| for res in | visual_predict_res: |     |     |     |
| ---------- | ------------------- | --- | --- | --- |
34
visual_info_list.append(res["visual_info"])
35
| 36 layout_parsing_result |     | = res["layout_parsing_result"] |     |     |
| ------------------------ | --- | ------------------------------ | --- | --- |
37
| vector_info | = pipeline.build_vector( |     |     |     |
| ----------- | ------------------------ | --- | --- | --- |
38
visual_info_list,
39
flag_save_bytes_vector=True,
40
retriever_config=retriever_config)
41
42
| chat_result | = pipeline.chat( |     |     |     |
| ----------- | ---------------- | --- | --- | --- |
43
key_list=["number of people"],
44
visual_info=visual_info_list,
45
vector_info=vector_info,
46
47 mllm_predict_info=mllm_predict_info,
48 chat_bot_config=chat_bot_config,
retriever_config=retriever_config)
49
print(chat_result)
50
23

| C. More | details | on MCP host | configuration |     |     |
| ------- | ------- | ----------- | ------------- | --- | --- |
HereareseveralexampleconfigurationsfortheMCPhostinClaudeforDesktop,illustrating
howtoconnecttoaPaddleOCRMCPserver. Eachconfigurableparametermaybespecified
eitherviaenvironmentvariables(asshownintheenvfield)orviacommand-linearguments(as
shownintheargsfield).
1. UsingthelocalPythonlibrary:
1 {
| "mcpServers": |     | {   |     |     |     |
| ------------- | --- | --- | --- | --- | --- |
2
| "paddleocr-ocr": |     | {   |     |     |     |
| ---------------- | --- | --- | --- | --- | --- |
3
|     | "command": | "paddleocr_mcp", |     |     |     |
| --- | ---------- | ---------------- | --- | --- | --- |
4
| 5   | "args": [   |         |     |     |     |
| --- | ----------- | ------- | --- | --- | --- |
| 6   | "--device", | "gpu:1" |     |     |     |
],
7
"env": {
8
|     | "PADDLEOCR_MCP_PIPELINE": |     | "OCR", |     |     |
| --- | ------------------------- | --- | ------ | --- | --- |
9
| 10  | "PADDLEOCR_MCP_PPOCR_SOURCE": |     |     | "local" |     |
| --- | ----------------------------- | --- | --- | ------- | --- |
| 11  | }                             |     |     |         |     |
}
12
}
13
}
14
2. UsingaPaddlePaddleAIStudioservice:
{
1
| 2 "mcpServers":  |     | {   |     |     |     |
| ---------------- | --- | --- | --- | --- | --- |
| "paddleocr-ocr": |     | {   |     |     |     |
3
|     | "command": | "paddleocr_mcp", |     |     |     |
| --- | ---------- | ---------------- | --- | --- | --- |
4
"args": [
5
|     | "--timeout", | "60" |     |     |     |
| --- | ------------ | ---- | --- | --- | --- |
6
| 7   | ],                        |     |        |     |     |
| --- | ------------------------- | --- | ------ | --- | --- |
| 8   | "env": {                  |     |        |     |     |
|     | "PADDLEOCR_MCP_PIPELINE": |     | "OCR", |     |     |
9
|     | "PADDLEOCR_MCP_PPOCR_SOURCE": |     |     | "aistudio", |     |
| --- | ----------------------------- | --- | --- | ----------- | --- |
10
|     | "PADDLEOCR_MCP_SERVER_URL": |     |     | "<server-url>", |     |
| --- | --------------------------- | --- | --- | --------------- | --- |
11
| 12  | "PADDLEOCR_MCP_AISTUDIO_ACCESS_TOKEN": |     |     |     | "<access-token>" |
| --- | -------------------------------------- | --- | --- | --- | ---------------- |
| 13  | }                                      |     |     |     |                  |
}
14
}
15
}
16
3. Usingaself-hostedservice:
1 {
| 2 "mcpServers":  |     | {   |     |     |     |
| ---------------- | --- | --- | --- | --- | --- |
| "paddleocr-ocr": |     | {   |     |     |     |
3
|     | "command": | "paddleocr_mcp", |     |     |     |
| --- | ---------- | ---------------- | --- | --- | --- |
4
"args": [],
5
"env": {
6
| 7   | "PADDLEOCR_MCP_PIPELINE":     |     | "OCR", |                |     |
| --- | ----------------------------- | --- | ------ | -------------- | --- |
|     | "PADDLEOCR_MCP_PPOCR_SOURCE": |     |        | "self_hosted", |     |
8
|     | "PADDLEOCR_MCP_SERVER_URL": |     |     | "<server-url>" |     |
| --- | --------------------------- | --- | --- | -------------- | --- |
9
}
10
}
11
12 }
}
13
24

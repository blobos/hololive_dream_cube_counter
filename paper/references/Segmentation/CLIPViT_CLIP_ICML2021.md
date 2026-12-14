Learning Transferable Visual Models From Natural Language Supervision
AlecRadford*1 JongWookKim*1 ChrisHallacy1 AdityaRamesh1 GabrielGoh1 SandhiniAgarwal1
GirishSastry1 AmandaAskell1 PamelaMishkin1 JackClark1 GretchenKrueger1 IlyaSutskever1
|     |     | Abstract |     |     | interface(McCannetal.,2018;Radfordetal.,2019;Raffel |     |     |     |     |     |
| --- | --- | -------- | --- | --- | --------------------------------------------------- | --- | --- | --- | --- | --- |
etal.,2019)hasenabledtask-agnosticarchitecturestozero-
SOTAcomputervisionsystemsaretrainedtopre-
|     |     |     |     |     | shottransfertodownstreamdatasets. |     |     | Flagshipsystemslike |     |     |
| --- | --- | --- | --- | --- | --------------------------------- | --- | --- | ------------------- | --- | --- |
dictafixedsetofpredeterminedobjectcategories.
|      |            |                     |        |       | GPT-3 (Brown | et  | al., 2020) | are now | competitive | across |
| ---- | ---------- | ------------------- | ------ | ----- | ------------ | --- | ---------- | ------- | ----------- | ------ |
| This | restricted | form of supervision | limits | their |              |     |            |         |             |        |
manytaskswithbespokemodelswhilerequiringlittletono
generalityandusabilitysinceadditionallabeled
datasetspecifictrainingdata.
| data | is needed | to specify | any other visual | con- |     |     |     |     |     |     |
| ---- | --------- | ---------- | ---------------- | ---- | --- | --- | --- | --- | --- | --- |
Theseresultssuggestthattheaggregatesupervisionacces-
| cept. | Learningdirectlyfromrawtextaboutim- |     |     |     |     |     |     |     |     |     |
| ----- | ----------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
agesisapromisingalternativewhichleveragesa sibletomodernpre-trainingmethodswithinweb-scalecol-
muchbroadersourceofsupervision. Wedemon- lectionsoftextsurpassesthatofhigh-qualitycrowd-labeled
stratethatthesimplepre-trainingtaskofpredict- NLPdatasets. However, inotherfieldssuchascomputer
ingwhichcaptiongoeswithwhichimageisan vision it is still standard practice to pre-train models on
crowd-labeleddatasetssuchasImageNet(Dengetal.,2009).
efficientandscalablewaytolearnSOTAimage
representationsfromscratchonadatasetof400 Could scalable pre-training methods which learn directly
million(image,text)pairscollectedfromtheinter- fromwebtextresultinasimilarbreakthroughincomputer
net.Afterpre-training,naturallanguageisusedto vision? Priorworkisencouraging.
referencelearnedvisualconcepts(ordescribenew
Joulinetal.(2016)demonstratedthatCNNstrainedtopre-
ones)enablingzero-shottransferofthemodelto
dictwordsinimagecaptionscanlearnrepresentationscom-
| downstreamtasks.                   |     | Westudyperformanceonover |     |          |               |          |           |                   |            |          |
| ---------------------------------- | --- | ------------------------ | --- | -------- | ------------- | -------- | --------- | ----------------- | ---------- | -------- |
|                                    |     |                          |     |          | petitive with | ImageNet | training. | Li et             | al. (2017) | then ex- |
| 30differentcomputervisiondatasets, |     |                          |     | spanning |               |          |           |                   |            |          |
|                                    |     |                          |     |          | tended this   | approach | to        | predicting phrase | n-grams    | in ad-   |
taskssuchasOCR,actionrecognitioninvideos,
ditiontoindividualwordsanddemonstratedtheabilityof
geo-localization,andmanytypesoffine-grained
|           |                 |           |                      |      | their system     | to zero-shot |          | transfer to other | image         | classifi- |
| --------- | --------------- | --------- | -------------------- | ---- | ---------------- | ------------ | -------- | ----------------- | ------------- | --------- |
| object    | classification. | The       | model transfers      | non- |                  |              |          |                   |               |           |
|           |                 |           |                      |      | cation datasets. |              | Adopting | more recent       | architectures | and       |
| trivially | to most         | tasks and | is often competitive |      |                  |              |          |                   |               |           |
pre-trainingapproaches,VirTex(Desai&Johnson,2020),
withafullysupervisedbaselinewithouttheneed
|                                |     |     |                |     | ICMLM     | (Bulent    | Sariyildiz | et al., 2020),        | and | ConVIRT |
| ------------------------------ | --- | --- | -------------- | --- | --------- | ---------- | ---------- | --------------------- | --- | ------- |
| foranydatasetspecifictraining. |     |     | Forinstance,we |     |           |            |            |                       |     |         |
|                                |     |     |                |     | (Zhang et | al., 2020) | have       | recently demonstrated |     | the po- |
matchtheaccuracyoftheoriginalResNet50on
|     |     |     |     |     | tential of | transformer-based |     | language | modeling, | masked |
| --- | --- | --- | --- | --- | ---------- | ----------------- | --- | -------- | --------- | ------ |
ImageNetzero-shotwithoutneedingtouseanyof
languagemodeling,andcontrastiveobjectivestolearnim-
the1.28milliontrainingexamplesitwastrained
agerepresentationsfromtext.
on. Wereleaseourcodeandpre-trainedmodel
|     |     |     |     |     | However, | the aforementioned |     | models | still under-perform |     |
| --- | --- | --- | --- | --- | -------- | ------------------ | --- | ------ | ------------------- | --- |
weightsathttps://github.com/OpenAI/CLIP.
currentSOTAcomputervisionmodelssuchasBigTrans-
|     |     |     |     |     | fer (Kolesnikov | et  | al., 2019) | and the | weakly | supervised |
| --- | --- | --- | --- | --- | --------------- | --- | ---------- | ------- | ------ | ---------- |
1.IntroductionandMotivatingWork ResNeXt (Mahajan et al., 2018). A crucial difference is
|     |     |     |     |     | scale. While | Mahajan | et  | al. (2018) and | Kolesnikov | et al. |
| --- | --- | --- | --- | --- | ------------ | ------- | --- | -------------- | ---------- | ------ |
Pre-training methods which learn directly from raw text (2019)trainedforacceleratoryearsonmillionstobillions
haverevolutionizedNLPoverthelastfewyears(Dai&Le, ofimages,VirTex,ICMLM,andConVIRTtrainedforac-
2015;Petersetal.,2018;Howard&Ruder,2018;Radford celeratordaysononetotwohundredthousandimages. We
| etal.,2018;Devlinetal.,2018;Raffeletal.,2019). |     |     |     | The |            |         |       |               |          |        |
| ---------------------------------------------- | --- | --- | --- | --- | ---------- | ------- | ----- | ------------- | -------- | ------ |
|                                                |     |     |     |     | close this | gap and | study | the behaviors | of image | models |
developmentof“text-to-text”asastandardizedinput-output trainedfromnaturallanguagesupervisionatlargescale. We
demonstratethatasimplifiedversionofConVIRTtrained
| *Equalcontribution |     | 1OpenAI,SanFrancisco,CA94110,USA. |     |     |     |     |     |     |     |     |
| ------------------ | --- | --------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
fromscratch,whichwecallCLIP,forContrastiveLanguage-
| Correspondenceto: |     | <{alec,jongwook}@openai.com>. |     |     |     |     |     |     |     |     |
| ----------------- | --- | ----------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
ImagePre-training,isanefficientandscalablemethodof
|             |        | 38th          |            |            | learningfromnaturallanguagesupervision. |     |     |     | Wefindthat |     |
| ----------- | ------ | ------------- | ---------- | ---------- | --------------------------------------- | --- | --- | --- | ---------- | --- |
| Proceedings | of the | International | Conference | on Machine |                                         |     |     |     |            |     |
Learning,PMLR139,2021.Copyright2021bytheauthor(s).

LearningTransferableVisualModelsFromNaturalLanguageSupervision
(1) Contrastive pre-training (2) Create dataset classifier from label text
plane
car
| P P e e p p p p e e r r 	 	 t t h h | e e T e x t |     |     |     |     |     |     |     |     |     |     |     |
| ----------------------------------- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
a uP sP e se p ip p ep e 	e r pr 	 u	 t pt h ph e e A 	 p h o t o 	 o f T e x t
a a u a u s u s s s s i s i e i e 	 e 	 p 	 p u p u u p p En c o d er … dog a 	 { o b j e c t } . En c o d er
|     |     |     |     |       | ⋮ ⋮ |     |     |     |     |     |     | …   |
| --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- | --- |
|     |     |     | T1  | T2 T3 | TN  |     |     |     |     |     |     |     |
…
bird
|     |     |     | I1 I1·T1 | I1·T2 I1·T3 | … I1·TN |     |     |     |     |     |     |     |
| --- | --- | --- | -------- | ----------- | ------- | --- | --- | --- | --- | --- | --- | --- |
(3) Use for zero-shot prediction
|     |              |     | I2 I2·T1 | I2·T2 I2·T3 | I2·TN   |     |       |     |     | T1 T2       | T3    | TN      |
| --- | ------------ | --- | -------- | ----------- | ------- | --- | ----- | --- | --- | ----------- | ----- | ------- |
|     |              |     |          |             | …       |     |       |     |     |             |       | …       |
|     | I m a g e    |     | I3 I3·T1 | I3·T2 I3·T3 | … I3·TN |     |       |     |     |             |       |         |
|     | E n c o d er |     |          |             |         |     | I m a | g e | I1  | I1·T1 I1·T2 | I1·T3 | … I1·TN |
E n c o d er
|     |     | ⋮   | ⋮ ⋮      | ⋮ ⋮         | ⋱ ⋮     |     |     |     |     |     |                |     |
| --- | --- | --- | -------- | ----------- | ------- | --- | --- | --- | --- | --- | -------------- | --- |
|     |     |     | IN IN·T1 | IN·T2 IN·T3 | … IN·TN |     |     |     |     | A	  | p h o t o 	 of |     |
	 a 	 d o g .
Figure1.Summaryofourapproach.Whilestandardimagemodelsjointlytrainanimagefeatureextractorandalinearclassifiertopredict
somelabel,CLIPjointlytrainsanimageencoderandatextencodertopredictthecorrectpairingsofabatchof(image,text)training
examples.Attesttimethelearnedtextencodersynthesizesazero-shotlinearclassifierbyembeddingthenamesordescriptionsofthe
targetdataset’sclasses.
CLIP learns to perform a wide set of tasks during pre- largequantitiesofdataofthisformavailablepubliclyon
training including OCR, geo-localization, action recogni- the internet. To test this we constructed a new dataset of
tion,andoutperformsthebestpubliclyavailableImageNet 400million(image,text)pairscollectedformavarietyof
modelwhilebeingmorecomputationallyefficient. Wealso publicly available sources on the Internet. To attempt to
findthatzero-shotCLIPmodelsaremuchmorerobustthan cover as broad a set of visual concepts as possible, we
equivalentaccuracysupervisedImageNetmodels. search for (image, text) pairs as part of the construction
processwhosetextincludesoneofasetof500,000queries.
|     |     |     |     |     | We approximately |     | class | balance | the | results | by including |     |
| --- | --- | --- | --- | --- | ---------------- | --- | ----- | ------- | --- | ------- | ------------ | --- |
2.Approach
|     |     |     |     |     | up to 20,000 | (image, | text) | pairs | per | query. | The resulting |     |
| --- | --- | --- | --- | --- | ------------ | ------- | ----- | ----- | --- | ------ | ------------- | --- |
Atthecoreofourworkistheideaoflearningperception datasethasasimilartotalwordcountastheWebTextdataset
fromthesupervisioncontainedinnaturallanguagepaired used to train GPT-2. We refer to this dataset as WIT for
1
| with images. | In the following | subsections |     | we detail | our WebImageText. |     |     |     |     |     |     |     |
| ------------ | ---------------- | ----------- | --- | --------- | ----------------- | --- | --- | --- | --- | --- | --- | --- |
specificapproach.
2.2.SelectinganEfficientPre-TrainingMethod
2.1.CreatingaSufficientlyLargeDataset
|     |     |     |     |     | Ourinitialapproach, |     | similartoVirTex, |     |     | jointlytrainedan |     |     |
| --- | --- | --- | --- | --- | ------------------- | --- | ---------------- | --- | --- | ---------------- | --- | --- |
Existingworkhasmainlyusedthreedatasets,MS-COCO image CNN and text transformer from scratch to predict
(Linetal.,2014),VisualGenome(Krishnaetal.,2017),and thecaptionofanimage. However,weencountereddifficul-
YFCC100M(Thomeeetal.,2016). WhileMS-COCOand ties efficiently scaling this method. In Figure 2 we show
VisualGenomearehighqualitycrowd-labeleddatasets,they that a 63 million parameter transformer language model,
aresmallbymodernstandardswithapproximately100,000 whichalreadyusestwicethecomputeofitsResNet50im-
trainingphotoseach. Bycomparison,othercomputervision age encoder, learns to recognize ImageNet classes three
systemsaretrainedonupto3.5billionInstagramphotos timesslowerthananapproachsimilartoJoulinetal.(2016)
(Mahajanetal.,2018). YFCC100M,at100millionphotos, thatpredictsabag-of-wordsencodingofthesametext.
isapossiblealternative,butthemetadataforeachimageis
Recentworkincontrastiverepresentationlearninghasfound
| sparseandofvaryingquality.          |                           | Manyimagesuseautomati- |     |                 |                                      |     |            |     |            |                    |                |     |
| ----------------------------------- | ------------------------- | ---------------------- | --- | --------------- | ------------------------------------ | --- | ---------- | --- | ---------- | ------------------ | -------------- | --- |
|                                     |                           |                        |     |                 | that contrastive                     |     | objectives | can | outperform |                    | the equivalent |     |
| callygeneratedfilenameslike20160716 |                           |                        |     | 113957.JPG      |                                      |     |            |     |            |                    |                |     |
|                                     |                           |                        |     |                 | predictiveobjective(Tianetal.,2019). |     |            |     |            | Notingthisfinding, |                |     |
| as “titles”                         | or contain “descriptions” |                        | of  | camera exposure |                                      |     |            |     |            |                    |                |     |
settings. After filtering to keep only images with natural 1Thebasequerylistisallwordsoccurringatleast100timesin
languagetitlesand/ordescriptionsinEnglish,thedataset theEnglishversionofWikipedia.Thisisaugmentedwithbi-grams
shrunkbyafactorof6toonly15millionphotos. Thisis withhighpointwisemutualinformationforthepair(Church&
Hanks,1990)aswellasthenamesofallWikipediaarticlesabovea
approximatelythesamesizeasImageNet.
certainsearchvolume.FinallyallWordNet(Miller,1995)synsets
Amajormotivationfornaturallanguagesupervisionisthe notalreadyinthequerylistareadded.

LearningTransferableVisualModelsFromNaturalLanguageSupervision
# image_encoder - ResNet or Vision Transformer
| 40  |     |     |     |     |     | # text_encoder  - CBOW or Text Transformer |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ------------------------------------------ | --- | --- | --- | --- | --- | --- |
# I[n, h, w, c] - minibatch of aligned images
35
# T[n, l]       - minibatch of aligned texts
ycaruccA teNegamI tohS-oreZ
# W_i[d_i, d_e] - learned proj of image to embed
30
# W_t[d_t, d_e] - learned proj of text to embed
# t             - learned temperature parameter
25
# extract feature representations of each modality
20
I_f = image_encoder(I) #[n, d_i]
|     | 4X efficiency |     | 3X efficiency |     |     |     |     |     |     |     |     |     |
| --- | ------------- | --- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
T_f = text_encoder(T)  #[n, d_t]
15
# joint multimodal embedding [n, d_e]
10
I_e = l2_normalize(np.dot(I_f, W_i), axis=1)
|     |     | Bag of Words Contrastive (CLIP) |     |     |     | T_e = l2_normalize(np.dot(T_f, W_t), axis=1) |     |     |     |     |     |     |
| --- | --- | ------------------------------- | --- | --- | --- | -------------------------------------------- | --- | --- | --- | --- | --- | --- |
| 5   |     | Bag of Words Prediction         |     |     |     |                                              |     |     |     |     |     |     |
Transformer Language Model
# scaled pairwise cosine similarities [n, n]
| 0      |     |      |      |     |      | logits = np.dot(I_e, T_e.T) * np.exp(t) |     |     |     |     |     |     |
| ------ | --- | ---- | ---- | --- | ---- | --------------------------------------- | --- | --- | --- | --- | --- | --- |
| 2M 33M | 67M | 134M | 268M |     | 400M |                                         |     |     |     |     |     |     |
# of images processed
# symmetric loss function
labels = np.arange(n)
| Figure2.CLIP | is much | more efficient | at  | zero-shot | transfer |     |     |     |     |     |     |     |
| ------------ | ------- | -------------- | --- | --------- | -------- | --- | --- | --- | --- | --- | --- | --- |
loss_i = cross_entropy_loss(logits, labels, axis=0)
thanourimagecaptionbaseline. Althoughhighlyexpressive, loss_t = cross_entropy_loss(logits, labels, axis=1)
wefoundthattransformer-basedlanguagemodelsarerelatively loss   = (loss_i + loss_t)/2
| weakatzero-shotImageNetclassification. |     |     | Here,weseethatit |     |     |     |     |     |     |     |     |     |
| -------------------------------------- | --- | --- | ---------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
learns3xslowerthanabaselinewhichpredictsabag-of-words Figure3.Numpy-likepseudocodeforthecoreofanimplementa-
| (BoW)encodingofthetext(Joulinetal.,2016). |     |     |     | Swappingthe |     | tionofCLIP. |     |     |     |     |     |     |
| ----------------------------------------- | --- | --- | --- | ----------- | --- | ----------- | --- | --- | --- | --- | --- | --- |
predictionobjectiveforthecontrastiveobjectiveofCLIPfurther
improvesefficiencyanother4x.
Wealsoremovethetexttransformationfunctiont
u which
weexploredtrainingasystemtosolvethepotentiallyeas-
|     |     |     |     |     |     | samples | a single | sentence | at uniform | from | the | text since |
| --- | --- | --- | --- | --- | --- | ------- | -------- | -------- | ---------- | ---- | --- | ---------- |
ierproxytaskofpredictingonlywhichtextasawholeis
manyofthe(image,text)pairsinCLIP’spre-trainingdataset
pairedwithwhichimageandnottheexactwordsofthattext.
|     |     |     |     |     |     | areonlyasinglesentence. |     |     | Wealsosimplifytheimagetrans- |     |     |     |
| --- | --- | --- | --- | --- | --- | ----------------------- | --- | --- | ---------------------------- | --- | --- | --- |
Startingwiththesamebag-of-wordsencodingbaseline,we
|     |     |     |     |     |     | formationfunctiont |     | .   | Arandomsquarecropfromresized |     |     |     |
| --- | --- | --- | --- | --- | --- | ------------------ | --- | --- | ---------------------------- | --- | --- | --- |
v
swappedthepredictiveobjectiveforacontrastiveobjective imagesistheonlydataaugmentationusedduringtraining.
inFigure2,observedafurther4xefficiencyimprovement
Finally,thetemperatureparameterwhichcontrolstherange
intherateofzero-shottransfertoImageNet.
ofthelogitsinthesoftmax,τ,isdirectlyoptimizedduring
GivenabatchofN (image,text)pairs,CLIPistrainedto trainingasalog-parameterizedmultiplicativescalartoavoid
predictwhichoftheN ×N possible(image,text)pairings turningasahyper-parameter.
| acrossabatchactuallyoccurred. |     |     | Todothis,CLIPlearnsa |     |     |     |     |     |     |     |     |     |
| ----------------------------- | --- | --- | -------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
multi-modalembeddingspacebyjointlytraininganimage 2.3.ChoosingandScalingaModel
encoderandtextencodertomaximizethecosinesimilar-
|            |           |                 |     |       |            | We consider | two | different | architectures | for | the     | image en- |
| ---------- | --------- | --------------- | --- | ----- | ---------- | ----------- | --- | --------- | ------------- | --- | ------- | --------- |
| ity of the | image and | text embeddings | of  | the N | real pairs |             |     |           |               |     |         |           |
|            |           |                 |     |       |            | coder. For  | the | first, we | use ResNet50  | (He | et al., | 2016a)    |
inthebatchwhileminimizingthecosinesimilarityofthe
embeddingsoftheN2−N as the base architecture for the image encoder due to its
|     |     | incorrectpairings. |     | Weoptimize |     |     |     |     |     |     |     |     |
| --- | --- | ------------------ | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
widespreadadoptionandprovenperformance.Wemakesev-
asymmetriccrossentropylossoverthesesimilarityscores.
eralmodificationstotheoriginalversionusingtheResNetD
InFigure3weincludepseudocodeforthecoreofanimple-
|     |     |     |     |     |     | improvements |     | from He | et al. (2019) | and | the antialiased |     |
| --- | --- | --- | --- | --- | --- | ------------ | --- | ------- | ------------- | --- | --------------- | --- |
mentationofCLIP.Thisbatchconstructiontechniqueand
|     |     |     |     |     |     | rect-2 blur | pooling | from | Zhang (2019). |     | We also | replace |
| --- | --- | --- | --- | --- | --- | ----------- | ------- | ---- | ------------- | --- | ------- | ------- |
objectivewasfirstintroducedasthemulti-classN-pairloss
theglobalaveragepoolinglayerwithanattentionpooling
Sohn(2016)andwasrecentlyadaptedforcontrastive(text,
|                       |     |             |            |     |         | mechanism. | Theattentionpoolingisimplementedasasin- |     |     |     |     |     |
| --------------------- | --- | ----------- | ---------- | --- | ------- | ---------- | --------------------------------------- | --- | --- | --- | --- | --- |
| image) representation |     | learning in | the domain | of  | medical |            |                                         |     |     |     |     |     |
glelayerof“transformer-style”multi-headQKVattention
imagingbyZhangetal.(2020).
wherethequeryisconditionedontheglobalaverage-pooled
Sinceover-fittingisnotamajorconcern,thedetailsoftrain- representationoftheimage. Forthesecondarchitecture,we
ingCLIParesimplifiedcomparedtoZhangetal.(2020). experimentwiththerecentlyintroducedVisionTransformer
WetrainCLIPfromscratchinsteadofinitializingwithpre- (ViT) (Dosovitskiy et al., 2020). We closely follow their
trainedweights. Weremovethenon-linearprojectionbe- implementationwithonlytheminormodificationofadding
tween the representation and the contrastive embedding an additional layer normalization to the combined patch
space. Weuseonlyalinearprojectiontomapfromeachen- andpositionembeddingsbeforethetransformerandusea
coder’srepresentationtothemulti-modalembeddingspace. slightlydifferentinitializationscheme.

LearningTransferableVisualModelsFromNaturalLanguageSupervision
| The text | encoder is a | Transformer | (Vaswani | et al., | 2017) |     |     |     |     |     |     |
| -------- | ------------ | ----------- | -------- | ------- | ----- | --- | --- | --- | --- | --- | --- |
with the architecture modifications described in Radford aYahoo ImageNet SUN
| et al. (2019).            | As a base | size we                   | use a | 12-layer 512-wide |     |               |     |      |     |      |      |
| ------------------------- | --------- | ------------------------- | ----- | ----------------- | --- | ------------- | --- | ---- | --- | ---- | ---- |
|                           |           |                           |       |                   |     | VisualN-Grams |     | 72.4 |     | 11.5 | 23.0 |
| modelwith8attentionheads. |           | Thetransformeroperatesona |       |                   |     |               |     |      |     |      |      |
|                           |           |                           |       |                   |     | CLIP          |     | 98.4 |     | 76.2 | 58.5 |
lower-casedbytepairencoding(BPE)representationofthe
| text(Sennrichetal.,2015). |     | Thetextsequenceisbracketed |     |     |     |     |     |     |     |     |     |
| ------------------------- | --- | -------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Table1.ComparingCLIPtopriorzero-shottransferimageclassi-
with[SOS]and[EOS]tokensandtheactivationsofthe
ficationwork.CLIPimprovesperformanceonallthreedatasetsby
[EOS]
highest layer of the transformer at the token are alargeamount.Thisimprovementreflectsmanydifferencessince
usedasthefeaturerepresentationofthetextwhichislayer
thedevelopmentofVisualN-Grams(Lietal.,2017).
normalizedandthenlinearlyprojectedintothemulti-modal
embeddingspace.Maskedself-attentionwasusedinthetext
encodertopreservetheabilitytoaddlanguagemodelingas
anauxiliaryobjective,thoughexplorationofthisisleftas
thisasawayofmeasuringthetasklearningcapabilityofa
futurework.
system(asopposedtoitsrepresentationlearningcapability).
Whilepreviouscomputervisionresearchhasoftenscaled Foreachdataset,weusethenamesofalltheclassesinthe
modelsbyincreasingthewidth(Mahajanetal.,2018)or
datasetasthesetofpotentialtextpairingsandpredictthe
depth(Heetal.,2016a)inisolation,fortheResNetimage
mostprobable(image,text)pairaccordingtoCLIP.Weaddi-
encodersweadapttheapproachofTan&Le(2019)which tionallyexperimentwithprovidingCLIPwithtextprompts
foundthatallocatingadditionalcomputeacrossallofwidth,
tohelpspecifythetaskaswellasensemblingmultipleof
depth,andresolutionoutperformsallocatingittoonlyone
|            |                                        |     |     |     |     | these templates | in order | to  | boost performance. |     | However, |
| ---------- | -------------------------------------- | --- | --- | --- | --- | --------------- | -------- | --- | ------------------ | --- | -------- |
| dimension. | Weuseasimplevariantwhichallocatesaddi- |     |     |     |     |                 |          |     |                    |     |          |
sincethevastmajorityofunsupervisedandself-supervised
tionalcomputeequallytoincreasingthewidth,depth,and
computervisionresearchfocusesonrepresentationlearning,
resolutionofthemodel. Forthetextencoder,weonlyscale wealsoinvestigatethisforCLIPusingthecommonlinear
thewidthofthemodeltobeproportionaltothecalculated
probeprotocol.
increaseinwidthoftheResNetanddonotscalethedepth
atall,aswefoundCLIP’sperformancetobelesssensitive
3.Analysis
tothetextencoder.
3.1.InitialComparisontoVisualN-Grams
2.4.Pre-training
|     |     |     |     |     |     | To our knowledge, |     | Visual | N-Grams | (Li et al., | 2017) first |
| --- | --- | --- | --- | --- | --- | ----------------- | --- | ------ | ------- | ----------- | ----------- |
Wetrainaseriesof5ResNetsand3VisionTransformers. studiedzero-shottransfertoexistingimageclassification
| For the ResNets | we train | a ResNet50, |     | a ResNet101, | and |                                    |     |     |     |                 |     |
| --------------- | -------- | ----------- | --- | ------------ | --- | ---------------------------------- | --- | --- | --- | --------------- | --- |
|                 |          |             |     |              |     | datasetsinthemannerdescribedabove. |     |     |     | Itisalsotheonly |     |
then3morewhichfollowEfficientNet-stylemodelscaling otherworkweareawareofthathasstudiedzero-shottrans-
anduseapproximately4x,16x,and64xthecomputeofa
|     |     |     |     |     |     | fer to standard | image | classification | datasets |     | using a task |
| --- | --- | --- | --- | --- | --- | --------------- | ----- | -------------- | -------- | --- | ------------ |
ResNet50. They are denoted as RN50x4, RN50x16, and agnosticpre-trainedmodel. InTable1wecompareVisual
RN50x64 respectively. For the Vision Transformers we N-GramstoCLIP.ThebestCLIPmodelimprovesaccuracy
| trainaViT-B/32,aViT-B/16,andaViT-L/14. |     |     |     | Thelargest |     |     |     |     |     |     |     |
| -------------------------------------- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- |
onImageNetfromaproofofconcept11.5%to76.2%and
ResNetmodel,RN50x64,took18daystotrainon592V100 matchestheperformanceoftheoriginalResNet50despite
GPUswhilethelargestVisionTransformertook12dayson
usingnoneofthe1.28millioncrowd-labeledtrainingexam-
| 256V100GPUs. | FortheViT-L/14wealsopre-trainata |     |     |     |     |                                                    |     |     |     |     |     |
| ------------ | -------------------------------- | --- | --- | --- | --- | -------------------------------------------------- | --- | --- | --- | --- | --- |
|              |                                  |     |     |     |     | ples. Additionally,thetop-5accuracyofCLIPmodelsare |     |     |     |     |     |
higher336pixelresolutionforoneadditionalepochtoboost noticeablyhigherandthismodelhasa95%top-5accuracy,
| performancesimilartoFixRes(Touvronetal.,2019). |     |     |     |     | We  |          |              |          |     |             |           |
| ---------------------------------------------- | --- | --- | --- | --- | --- | -------- | ------------ | -------- | --- | ----------- | --------- |
|                                                |     |     |     |     |     | matching | Inception-V4 | (Szegedy | et  | al., 2016). | The abil- |
denotethismodelasViT-L/14@336px. Unlessotherwise itytomatchtheperformanceofastrong,fullysupervised
| specified, | allresultsreportedinthispaperas“CLIP”use |          |         |            |       |          |                |         |          |      |               |
| ---------- | ---------------------------------------- | -------- | ------- | ---------- | ----- | -------- | -------------- | ------- | -------- | ---- | ------------- |
|            |                                          |          |         |            |       | baseline | in a zero-shot | setting | suggests | CLIP | is a signifi- |
| this model | which we                                 | found to | perform | best. Full | model |          |                |         |          |      |               |
cantsteptowardsflexibleandpracticalzero-shotcomputer
hyperparametersanddetailsareinsupplementarymaterial. vision classifiers. This comparison is not direct because
manydifferencesbetweenCLIPandVisualN-Gramswere
2.5.UsingCLIP not controlled for. As a closer comparison, we trained a
CLIPResNet50onthesameYFCC100MdatasetthatVi-
CLIPispre-trainedtopredictifanimageandatextsnip-
|                |          |         |          |         |       | sual N-Grams | was | trained | on and found | it  | matched their |
| -------------- | -------- | ------- | -------- | ------- | ----- | ------------ | --- | ------- | ------------ | --- | ------------- |
| pet are paired | together | in WIT. | To apply | CLIP to | down- |              |     |         |              |     |               |
reportedImageNetperformancewithinaV100GPUday.
| stream tasks, | we reuse | this capability |     | and study the | zero- |     |     |     |     |     |     |
| ------------- | -------- | --------------- | --- | ------------- | ----- | --- | --- | --- | --- | --- | --- |
Thisbaselinewasalsotrainedfromscratchinsteadofbeing
| shot transfer | performance | of CLIP | on  | standard computer |     |     |     |     |     |     |     |
| ------------- | ----------- | ------- | --- | ----------------- | --- | --- | --- | --- | --- | --- | --- |
initializedfrompre-trainedImageNetweightsasinVisual
| visiondatasets. | SimilartoRadfordetal.(2019)wemotivate |     |     |     |     |     |     |     |     |     |     |
| --------------- | ------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
N-Grams.

LearningTransferableVisualModelsFromNaturalLanguageSupervision
StanfordCars +28.9 results. Tostart,welookathowwellCLIP’szero-shotclas-
|     | Country211 | +23.2 |     |     |     |     |     |     |
| --- | ---------- | ----- | --- | --- | --- | --- | --- | --- |
sifiersperformwhencomparedtotheasimpleoff-the-shelf
|     | Food101 | +22.5 |     |     |     |     |     |     |
| --- | ------- | ----- | --- | --- | --- | --- | --- | --- |
Kinetics700 +14.5 baseline: fittingafullysupervised,regularized,logisticre-
SST2 +12.4 gressionclassifieronthefeaturesofthecanonicalResNet50.
|     | SUN397 | +7.8 |     |     |     |     |     |     |
| --- | ------ | ---- | --- | --- | --- | --- | --- | --- |
InFigure4weshowthiscomparisonacross27datasets.
|              | UCF101 | +7.7 |     |     |     |     |     |     |
| ------------ | ------ | ---- | --- | --- | --- | --- | --- | --- |
| HatefulMemes |        | +6.7 |     |     |     |     |     |     |
CIFAR10 +3.9 Zero-shotCLIPoutperformsthisbaselineslightlyandwins
CIFAR100 +3.0 on16ofthe 27datasets. Thedatasetzero-shotCLIPim-
|     | STL10   | +3.0 |     |           |             |                  |          |        |
| --- | ------- | ---- | --- | --------- | ----------- | ---------------- | -------- | ------ |
|     |         |      |     | proves by | the most is | STL10, a dataset | designed | to en- |
|     | FER2013 | +2.8 |     |           |             |                  |          |        |
Caltech101 +2.0 courageunsupervisedlearningbycontainingonlyalimited
ImageNet +1.9
|     |     |     |     | numberoflabeledexamples. |     | Zero-shotCLIP,withoutusing |     |     |
| --- | --- | --- | --- | ------------------------ | --- | -------------------------- | --- | --- |
OxfordPets +1.1
PascalVOC2007 +0.5 anytrainingexamples,achieves99.3%onthisdatasetwhich
-3.2 Birdsnap appearstobeanewSOTA.Onfine-grainedclassification
-10.0 MNIST
|     |     |     |     | tasks,weobserveawidespreadinperformance. |     |     |     | Ontwoof |
| --- | --- | --- | --- | ---------------------------------------- | --- | --- | --- | ------- |
-11.3 FGVCAircraft
-11.9 RESISC45 thesedatasets,StanfordCarsandFood101,zero-shotCLIP
-12.5 Flowers102
|     |     |     |     | outperforms | logistic regression | on  | ResNet50 features | by  |
| --- | --- | --- | --- | ----------- | ------------------- | --- | ----------------- | --- |
-16.6 DTD
-18.2 CLEVRCounts over 20% while on Flowers102 and FGVCAircraft, zero-
| -18.4 |     | GTSRB         |     | shotCLIPunderperformsbyover10%. |     |     | Wesuspectthese |     |
| ----- | --- | ------------- | --- | ------------------------------- | --- | --- | -------------- | --- |
| -19.5 |     | PatchCamelyon |     |                                 |     |     |                |     |
differencesareprimarilyduetovaryingamountsofper-task
| -34.0 |     | KITTI Distance |     |     |     |     |     |     |
| ----- | --- | -------------- | --- | --- | --- | --- | --- | --- |
-37.1 EuroSAT supervisionbetweenWITandImageNet. On“general”ob-
jectclassificationdatasetssuchasImageNet,CIFAR10,and
| −40 −30 −20 | −10 0 | 10 20 30 | 40  |     |     |     |     |     |
| ----------- | ----- | -------- | --- | --- | --- | --- | --- | --- |
Δ Score (%) PascalVOC2007 performance is relatively similar with a
Zero-Shot CLIP vs. Linear Probe on ResNet50 slight advantage for zero-shot CLIP. Zero-shot CLIP sig-
nificantlyoutperformsaResNet50ontwodatasetsmeasur-
Figure4.Zero-shot CLIP is competitive with a fully super- ing action recognition in videos. On Kinetics700, CLIP
visedbaseline. Acrossa27datasetevalsuite,azero-shotCLIP outperforms a ResNet50 by 14.5%. Zero-shot CLIP also
classifieroutperformsafullysupervisedlinearclassifierfittedon
|     |     |     |     | outperforms | a ResNet50’s | features | by 7.7% on | UCF101. |
| --- | --- | --- | --- | ----------- | ------------ | -------- | ---------- | ------- |
ResNet50featureson16datasets,includingImageNet.
Wespeculatethisisduetonaturallanguageprovidingwider
supervisionforvisualconceptsinvolvingverbs,compared
3.2.Zero-ShotPerformance tothenoun-centricobjectsupervisioninImageNet.
Incomputervision,zero-shotlearningusuallyreferstothe
Lookingatwherezero-shotCLIPnotablyunderperforms,
studyofgeneralizingtounseenobjectcategoriesinimage we see that zero-shot CLIP is quite weak on several spe-
classification (Lampert et al., 2009). We instead use the cialized,complex,orabstracttaskssuchassatelliteimage
terminabroadersenseandstudygeneralizationtounseen
classification(EuroSATandRESISC45),lymphnodetumor
datasets. We motivate this as a proxy for performing un- detection(PatchCamelyon),countingobjectsinsynthetic
seentasks,asaspiredtointhezero-datalearningpaperof
scenes(CLEVRCounts),self-drivingrelatedtaskssuchas
Larochelleetal.(2008). Whilemuchresearchinthefieldof Germantrafficsignrecognition(GTSRB),recognizingdis-
unsupervisedlearningfocusesontherepresentationlearn- tance to the nearest car (KITTI Distance). These results
ingcapabilitiesofmachinelearningsystems,wemotivate
|     |     |     |     | highlight | the poor capability | of zero-shot | CLIP | on more |
| --- | --- | --- | --- | --------- | ------------------- | ------------ | ---- | ------- |
studyingzero-shottransferasawayofmeasuringthetask- complextasks.Bycontrast,non-experthumanscanrobustly
learningcapabilitiesofmachinelearningsystems. Inthis performseveralofthesetasks, suchascounting, satellite
view, a dataset evaluates performance on a task on a spe- imageclassification,andtrafficsignrecognition,suggesting
cificdistribution. However,manypopularcomputervision significant room for improvement. However, we caution
datasetswerecreatedbytheresearchcommunityprimarily
thatitisunclearwhethermeasuringzero-shottransfer,as
asbenchmarkstoguidethedevelopmentofgenericimage opposedtofew-shottransfer,isameaningfulevaluationfor
classificationmethodsratherthanmeasuringperformance difficult tasks that a learner has no prior experience with,
onaspecifictask. Toourknowledge,VisualN-Grams(Li suchaslymphnodetumorclassificationforalmostallhu-
etal.,2017)firststudiedzero-shottransfertoexistingimage mans(andpossiblyCLIP).
classificationdatasetsinthemannerdescribedabove
Whilecomparingzero-shotperformancetofullysupervised
Toconductamorecomprehensiveanalysis,weimplement modelscontextualizesthetask-learningcapabilitiesofCLIP,
amuchlargerevaluationsuitedetailedinthesupplementary
comparingtofew-shotmethodsisamoredirectcomparison,
material. Intotalweexpandfromthe3datasetsreportedin sincezero-shotisitslimit. InFigure5,wevisualizehow
VisualN-Gramstoincludeover30datasetsandcompareto zero-shotCLIPcomparestofew-shotlogisticregressionon
over50existingcomputervisionsystemstocontextualize

LearningTransferableVisualModelsFromNaturalLanguageSupervision
75
3.3.RepresentationLearning
Linear Probe CLIP
70
Whilewehavefocusedonstudyingthetask-learningcapa-
65 Zero-Shot
|     |     |     | BiT-M (ImageNet-21K) |     | bilitiesofCLIPthroughzero-shottransfer,itismorecom- |     |     |     |
| --- | --- | --- | -------------------- | --- | --------------------------------------------------- | --- | --- | --- |
CLIP
)%( erocS egarevA 60 SimCLRv2 montostudytherepresentationlearningcapabilitiesofa
55 ResNet50 model. Weusealinearprobeevaluationprotocolbecauseit
requiresminimalhyper-parametertuningandhasstandard-
50
|     |     |     |     |     | izedevaluationprocedures.              |     | Pleaseseethesupplementary |     |
| --- | --- | --- | --- | --- | -------------------------------------- | --- | ------------------------- | --- |
| 45  |     |     |     |     | materialforfurtherdetailsonevaluation. |     |                           |     |
40
|     |     |     |     |     | Figure6summarizesourfindings.                          |     | Tominimizeselection |     |
| --- | --- | --- | --- | --- | ------------------------------------------------------ | --- | ------------------- | --- |
| 35  |     |     |     |     | effectsthatcouldraiseconcernsofconfirmationorreporting |     |                     |     |
bias,wefirststudyperformanceonthe12datasetevalua-
30
| 0 1 | 2 4 | 8   |     |     | 16  |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
tionsuitefromKornblithetal.(2019). Modelstrainedwith
# of labeled training examples per class
CLIPscaleverywellwithcomputeandourlargestmodel
slightlyoutperformsthebestexistingmodel(aNoisyStu-
Figure5.Zero-shotCLIPoutperformsfew-shotlinearprobes.
Zero-shotCLIPmatchestheaverageperformanceofa4-shotlinear dent EfficientNet-L2) on both overall score and compute
classifiertrainedonthesamefeaturespaceandnearlymatchesthe efficiency. WealsofindthatCLIPvisiontransformersare
bestresultsofa16-shotlinearclassifieracrosspubliclyavailable
about3xmorecomputeefficientthanCLIPResNets,which
| models. For | both BiT-M and | SimCLRv2, | the | best performing |     |     |     |     |
| ----------- | -------------- | --------- | --- | --------------- | --- | --- | --- | --- |
allowshigheroverallperformancewithinourcomputebud-
modelishighlighted.Lightgraylinesareothermodelsintheeval get. TheseresultsreplicatethefindingsofDosovitskiyetal.
suite. The20datasetswithatleast16examplesperclasswere
|     |     |     |     |     | (2020) which | reported | that vision transformers | are more |
| --- | --- | --- | --- | --- | ------------ | -------- | ------------------------ | -------- |
usedinthisanalysis.
computeefficientthanconvnetswhentrainedonsufficiently
|     |     |     |     |     | large datasets. | Our best | overall model ViT-L/14@336px |     |
| --- | --- | --- | --- | --- | --------------- | -------- | ---------------------------- | --- |
outperformsthebestexistingmodelacrossthisevaluation
thefeaturesofmanyimagemodelsincludingthebestpub- suitebyanaverageof2.6%.
liclyavailableImageNetmodels,self-supervisedlearning
CLIPmodelslearnawidersetoftasksthanhaspreviously
| methods,andCLIPitself. | Whileonemightexpectzero-shot |     |     |     |     |     |     |     |
| ---------------------- | ---------------------------- | --- | --- | --- | --- | --- | --- | --- |
beendemonstratedinasinglecomputervisionmodeltrained
| to underperform | one-shot, | we instead | find | that zero-shot |     |     |     |     |
| --------------- | --------- | ---------- | ---- | -------------- | --- | --- | --- | --- |
CLIPmatchestheperformanceof4-shotlogisticregression end-to-endfromrandominitialization. Thesetasksinclude
geo-localization,opticalcharacterrecognition,facialemo-
| onthesamefeaturespace. |     | Thisislikelyduetoakeydif- |     |     |     |     |     |     |
| ---------------------- | --- | ------------------------- | --- | --- | --- | --- | --- | --- |
ferencebetweenthezero-shotandfew-shotapproach. First, tion recognition, and action recognition. None of these
tasksaremeasuredintheevaluationsuiteofKornblithetal.
CLIP’szero-shotclassifierisgeneratedvianaturallanguage
|              |                     |     |             |           | (2019). Thiscouldbearguedtobeaformofselectionbias |     |     |     |
| ------------ | ------------------- | --- | ----------- | --------- | ------------------------------------------------- | --- | --- | --- |
| which allows | for visual concepts | to  | be directly | specified |                                                   |     |     |     |
(“communicated”). Bycontrast,“normal”supervisedlearn- inKornblithetal.(2019)’sstudytowardstasksthatoverlap
|     |     |     |     |     | with ImageNet. | To address | this, we also measure | perfor- |
| --- | --- | --- | --- | --- | -------------- | ---------- | --------------------- | ------- |
ingmustinferconceptsindirectlyfromtrainingexamples.
|     |     |     |     |     | manceonabroader27datasetevaluationsuite. |     |     | Thiseval- |
| --- | --- | --- | --- | --- | ---------------------------------------- | --- | --- | --------- |
Context-lessexample-basedlearninghasthedrawbackthat
uationsuite,detailedinAppendixAincludesdatasetsrep-
manydifferenthypothesescanbeconsistentwiththedata,
resentingtheaforementionedtasks,GermanTrafficSigns
| especiallyintheone-shotcase. |     | Asingleimageoftencon- |     |     |     |     |     |     |
| ---------------------------- | --- | --------------------- | --- | --- | --- | --- | --- | --- |
tainsmanydifferentvisualconcepts. Althoughacapable RecognitionBenchmark(Stallkampetal.,2011), aswell
asseveralotherdatasetsadaptedfromVTAB(Zhaietal.,
learnerisabletoexploitvisualcuesandheuristics,suchas
2019).Onthisbroaderevaluationsuite,thebenefitsofCLIP
assumingthattheconceptbeingdemonstratedistheprimary
aremoreclear.AllCLIPmodels,regardlessofscale,outper-
objectinanimage,thereisnoguarantee.
formallevaluatedsystemsintermsofcomputeefficiency.
| When comparing | zero-shot | CLIP | to few-shot | logistic | re- |     |     |     |
| -------------- | --------- | ---- | ----------- | -------- | --- | --- | --- | --- |
Theimprovementinaveragescoreofthebestmodelover
gression on the features of other models, zero-shot CLIP previoussystemsincreasesfrom2.6%to5%.
| roughly matches | the performance |     | of the best | performing |     |     |     |     |
| --------------- | --------------- | --- | ----------- | ---------- | --- | --- | --- | --- |
16-shotclassifierinourevaluationsuite,whichusesthefea-
3.4.RobustnesstoNaturalDistributionShift
turesofaBiT-MResNet152x2trainedonImageNet-21K.
We are certain that a BiT-L model trained on JFT-300M In2015,itwasannouncedthatadeeplearningmodelex-
wouldperformevenbetterbutthesemodelshavenotbeen ceededhumanperformanceontheImageNettestset(He
publicly released. That a BiT-M ResNet152x2 performs etal.,2015). However,researchinthesubsequentyearshas
best in a 16-shot setting is somewhat surprising since, as repeatedlyfoundthatthesemodelsstillmakemanysimple
mistakes(Dodge&Karam,2017;Geirhosetal.,2018;Al-
analyzedinSection3.3,theNoisyStudentEfficientNet-L2
outperformsitinafullysupervisedsettingbyalmost5%on cornetal.,2019),andnewbenchmarkstestingthesesystems
averageacross27datasets. hasoftenfoundtheirperformancetobemuchlowerthan

LearningTransferableVisualModelsFromNaturalLanguageSupervision
90
85
80
75
100 101 102
Forward-pass GFLOPs/image
)%(
erocS
egarevA
Linear probe average over Kornblith et al.'s 12 datasets
85
80
75
70
100 101 102
Forward-pass GFLOPs/image
)%(
erocS
egarevA
Linear probe average over all 27 datasets
CLIP-ViT Instagram-pretrained ViT (ImageNet-21k)
CLIP-ResNet SimCLRv2 BiT-M
EfficientNet-NoisyStudent BYOL BiT-S
EfficientNet MoCo ResNet
Figure6.LinearprobeperformanceofCLIPmodelsincomparisonwithSOTAcomputervisionmodels,includingEfficientNet
(Tan&Le,2019;Xieetal.,2020),MoCo(Chenetal.,2020b),Instagram-pretrainedResNeXtmodels(Mahajanetal.,2018;Touvron
etal.,2019),BiT(Kolesnikovetal.,2019),ViT(Dosovitskiyetal.,2020),SimCLRv2(Chenetal.,2020a),BYOL(Grilletal.,2020),and
theoriginalResNetmodels(Heetal.,2016b). (Left)Scoresareaveragedover12datasetsstudiedbyKornblithetal.(2019). (Right)
Scoresareaveragedover27datasetsthatcontainawidervarietyofdistributions.Dottedlinesindicatemodelsfine-tunedorevaluatedon
imagesatahigher-resolutionthanpre-training.Pleaseseesupplementarymaterialforindividualmodelscoresforeachdataset.
both human accuracy and ImageNet performance (Recht trainedorfine-tunedontheImageNetdataset. Istraining
etal.,2019;Barbuetal.,2019). Taorietal.(2020)isare- oradaptingtotheImageNetdatasetdistributionthecause
centcomprehensivestudymovingtowardsquantifyingand of the observed robustness gap? Intuitively, a zero-shot
understandingthisforImageNetmodels. Taorietal.(2020) modelshouldnotbeabletoexploitspuriouscorrelations
study how the performance of ImageNet models change orpatternsthatholdonlyonaspecificdistribution,sinceit
whenevaluatedonnaturaldistributionshifts. Theymeasure isnottrainedonthatdistribution. Thusitispossiblethat
performance on a set of 7 distribution shifts. Taori et al. zero-shot models exhibit higher effective robustness. In
(2020)findthataccuracyunderdistributionshiftincreases Figure7,wecomparetheperformanceofzero-shotCLIP
predictablywithImageNetaccuracyandiswellmodeled withexistingImageNetmodelsonnaturaldistributionshifts.
as a linear function of logit-transformed accuracy. Taori All zero-shot CLIP models improve effective robustness
et al. (2020) use this finding to propose that robustness byalargeamountandreducethegapbetweenImageNet
analysisshoulddistinguishbetweeneffectiveandrelative accuracy and accuracy under distribution shift by up to
robustness. Effective robustness measures improvements 75%. Zero-shot CLIP models trace a completely distinct
inaccuracyunderdistributionshiftabovewhatispredicted robustness frontier from all 204 prior models studied in
bythedocumentedrelationshipbetweenin-distributionand Taorietal.(2020). Theseresultssuggestthattherecentshift
out-of-distributionaccuracy. Relativerobustnesscaptures towardslarge-scaletaskanddatasetagnosticpre-training
anyimprovementinout-of-distributionaccuracy. Taorietal. combined with a reorientation towards zero-shot transfer
(2020)arguethatrobustnesstechniquesshouldaimtoim- evaluation (as advocated by Yogatama et al. (2019) and
provebotheffectiverobustnessandrelativerobustness. Linzen(2020))promotesthedevelopmentofmorerobust
systemsandprovidesamoreaccurateassessmentoftrue
However,almostallmodelsstudiedinTaorietal.(2020)are
modelperformance.

LearningTransferableVisualModelsFromNaturalLanguageSupervision
ImageNet Zero-Shot
| 100 |     |     |     |     |     |     | Dataset Examples |     | ResNet101 CLIP | Δ Score |
| --- | --- | --- | --- | --- | --- | --- | ---------------- | --- | -------------- | ------- |
Ideal robust model (y = x)
| )% ,1-pot( stesatad tfihs noitubirtsid larutan 7 no egarevA 95 | Zero-Shot CLIP                  |     |     |          |     |     |     |     |           |     |
| -------------------------------------------------------------- | ------------------------------- | --- | --- | -------- | --- | --- | --- | --- | --------- | --- |
|                                                                | Standard ImageNet training      |     |     | ImageNet |     |     |     |     | 76.2 76.2 | 0%  |
| 90                                                             | Exisiting robustness techniques |     |     |          |     |     |     |     |           |     |
85
80
|     |     |     |     | ImageNetV2 |     |     |     |     | 64.3 70.1 | +5.8% |
| --- | --- | --- | --- | ---------- | --- | --- | --- | --- | --------- | ----- |
75
70
65
|     |     |     |     | ImageNet-R |     |     |     |     | 37.7 88.9 | +51.2% |
| --- | --- | --- | --- | ---------- | --- | --- | --- | --- | --------- | ------ |
60
55
| 50  |     |     |     | ObjectNet |     |     |     |     | 32.6 72.3 | +39.7% |
| --- | --- | --- | --- | --------- | --- | --- | --- | --- | --------- | ------ |
45
40
ImageNet
| 35  |     |     |     |     |     |     |     |     | 25.2 60.2 | +35.0% |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --------- | ------ |
Sketch
30
25
| 20  |          |     |          | ImageNet-A |     |     |     |     | 2.7 77.1 | +74.4% |
| --- | -------- | --- | -------- | ---------- | --- | --- | --- | --- | -------- | ------ |
|     | 65 70 75 | 80  | 85 90 95 | 100        |     |     |     |     |          |        |
Average on class subsampled ImageNet (top-1, %)
Figure7.Zero-shotCLIPismuchmorerobusttodistributionshiftthanstandardImageNetmodels.(Left)Anidealrobustmodel
(dashedline)performsequallywellontheImageNetdistributionandonothernaturalimagedistributions.Zero-shotCLIPmodelsshrink
this“robustnessgap”byupto75%.Linearfitsonlogittransformedvaluesareshownwithbootstrapestimated95%confidenceintervals.
(Right)Visualizingdistributionshiftforbananas,aclasssharedacross5ofthe7naturaldistributionshiftdatasets.Theperformanceof
thebestzero-shotCLIPmodeliscomparedwithamodelthathasthesameperformanceontheImageNetvalidationset,ResNet101.
4.DataOverlapAnalysis highlightingthepotentialfordisparateimpactevenwhen
extremecareistakenforthoughtfulclassdesign.
Aconcernwithpre-trainingonaverylargeinternetdataset
is unintentional overlap with downstream evals. We con- Additionally,giventhatCLIPdoesnotneedtask-specific
trainingdata,itcanunlockcertainnichetaskswithgreater
ductedde-duplicationanalysistoinvestigatethiswithfull
detailsinthesupplementarymaterial. Outof35datasets ease. Someofthesetasksmayraiseprivacyorsurveillance
|                                              |     |     |     |     |         | related | risks, | which we explore | by testing CLIP’s | perfor- |
| -------------------------------------------- | --- | --- | --- | --- | ------- | ------- | ------ | ---------------- | ----------------- | ------- |
| studied,9datasetshavenodetectedoverlapatall. |     |     |     |     | Thereis |         |        |                  |                   |         |
amedianoverlapof2.2%andanaverageoverlapof3.2%. manceoncelebrityidentificationusingtheCelebAdataset
Due to this small amount of overlap, overall accuracy is (Liuetal.,2018). CLIPhasatop-1accuracyof59.2%for
“inthewild”celebrityimageclassificationwhenchoosing
rarelyshiftedbymorethan0.1%withonly7datasetsabove
thisthreshold. Ofthese,only2arestatisticallysignificant from 100 candidates and of 43.3% when choosing from
after Bonferroni correction. The max detected improve- 1000possiblechoices. Althoughit’snoteworthytoachieve
mentisonly0.6%onBirdsnap. Thisechosthefindingsof these results with task agnostic pre-training, this perfor-
similarduplicateanalysisinpreviousworkonlargescale manceisnotcompetitivewithwidelyavailableproduction
|               |         |     |                |            |        | levelmodels. |     | WeexplorechallengesthatCLIPposesinour |     |     |
| ------------- | ------- | --- | -------------- | ---------- | ------ | ------------ | --- | ------------------------------------- | --- | --- |
| pre-training. | Mahajan | et  | al. (2018) and | Kolesnikov | et al. |              |     |                                       |     |     |
(2019)detectedsimilaroverlapratesfortheirmodelsand supplementalmaterialsandhopethatthisworkmotivates
alsoobservedminimalchangesinoverallperformance. futureresearchonthecharacterizationofthecapabilities,
shortcomings,andbiasesofsuchmodels.
5.BroaderImpacts
6.Limitations
CLIPallowspeopletodesigntheirownclassifiersandre-
movestheneedfortask-specifictrainingdata. Howthese The performance of zero-shot CLIP is often just compet-
classes are designed heavily influences both model per- itivewiththesupervisedbaselineofalinearclassifieron
formance and model biases. For example, we find that ResNet-50 features. This baseline is now well below the
overallSOTA.Significantworkisstillneededtoimprove
| when | given a set | of labels | including Fairface | race | labels |     |     |     |     |     |
| ---- | ----------- | --------- | ------------------ | ---- | ------ | --- | --- | --- | --- | --- |
(Ka¨rkka¨inen&Joo,2019)andahandfulofegregiousterms thetasklearningandtransfercapabilitiesofCLIP.Wees-
suchas“criminal”and“animal”themodeltendstoclassify timatearounda1000xincreaseincomputeisrequiredfor
zero-shotCLIPtoreachoverallSOTAperformanceacross
imagesofpeopleaged0–20intheegregiouscategoryata
rateof 32.3%. However,whenweaddtheclass“child”to our evaluation suite. This is infeasible to train with cur-
|                                               |     |     |     |     |       | rent | hardware. | Further research | into improving | upon the |
| --------------------------------------------- | --- | --- | --- | --- | ----- | ---- | --------- | ---------------- | -------------- | -------- |
| thelistofpossibleclasses,thisbehaviourdropsto |     |     |     |     | 8.7%. |      |           |                  |                |          |
Wealsofounddiscrepanciesacrossgenderandraceforpeo- computationalanddataefficiencyofCLIPwillbenecessary.
plecategorizedintothe‘crime’and‘non-human’categories,
Despiteouremphasisonzero-shottransfer,werepeatedly

LearningTransferableVisualModelsFromNaturalLanguageSupervision
queried performance on validation sets to guide develop- atleastElhoseinyetal.(2013)andaformsimilartoCLIP’s
ment.Thisisunrealisticfortruezero-shotscenarios.Similar zero-shotclassifierwasexploredinLeiBaetal.(2015).
concernshavebeenraisedinthefieldofsemi-supervised
Natural language supervision has also been explored for
learning(Oliveretal.,2018). Anotherpotentialissueisour
tasks beyond image classification including video under-
selection of evaluation datasets. While we report results
standing(Ramanathanetal.,2013;Miechetal.,2019),Re-
onKornblithetal.(2019)’s12datasetevaluationsuiteasa
inforcementLearning(Hermannetal.,2017),andaburstof
standardizedcollection,ourmainanalysisusesasomewhat
recentworkonlearningjointmodelsofvisionandlanguage
haphazardcollectionof27datasetsthatisundeniablyco-
(Luetal.,2019;Tan&Bansal,2019;Chenetal.,2019;Li
adaptedwiththecapabilitiesofCLIP.Anewbenchmarkof
etal.,2020b;Yuetal.,2020)forcomplexjointtasksbeyond
tasksdesignedtoevaluatebroadzero-shottransfercapabili-
thosestudiedhereincludingvisualquestionanswering.
tieswouldhelpaddressthisissue.
Weemphasizethatspecifyingimageclassifiersthroughnat-
8.Conclusion
ural language is a flexible interface but this has its own
limitations. Manycomplextaskscanbedifficulttospecify Wehaveinvestigatedwhetheritispossibletotransferthe
justthroughtext. Actualtrainingexamplesareundeniably successoftask-agnosticweb-scalepre-traininginNLPto
usefulbutCLIPdoesnotoptimizeforfew-shotperformance another domain. We find that adopting this formula re-
directly. Wefallbacktofittinglinearclassifiersontopof sultsinsimilarbehaviorsemerginginthefieldofcomputer
CLIP’s features. This results in a counter-intuitive drop vision and discuss the social implications of this line of
in performance when transitioning from a zero-shot to a research. Inordertooptimizetheirtrainingobjective,CLIP
few-shotsetting. modelslearntoperformawidevarietyoftasksduringpre-
training.Thistasklearningcanthenbeleveragedvianatural
7.RelatedWork language prompting to enable zero-shot transfer to many
existingdatasets.Atsufficientscale,theperformanceofthis
Theideaoflearningtoperformcomputervisiontasksfrom approachcanbecompetitivewithtask-specificsupervised
naturallanguagesupervisionisbynomeansnew. Rather, modelsalthoughthereisstillroomformuchimprovement.
ourmaincontributionisstudyingitsbehavioratlargescale.
Over20yearsagoMorietal.(1999)exploredimproving ACKNOWLEDGMENTS
contentbasedimageretrievalbytrainingamodeltopredict
We’dliketothankthemillionsofpeopleinvolvedincreating
thenounsandadjectivesintextpairedwithimages. Quat-
thedataCLIPistrainedon. We’dalsoliketothankSusan
tonietal.(2007)demonstrateditwaspossibletolearnmore
Zhangforherworkonimageconditionallanguagemodels
dataefficientimagerepresentationsviamanifoldlearningin
whileatOpenAI,IshaanGulrajaniforcatchinganerrorin
theweightspaceofclassifierstrainedtopredictwordsinim-
thepseudocode,andIreneSolaiman,MilesBrundage,and
agecaptions. Srivastava&Salakhutdinov(2012)explored
GillianHadfieldfortheirthoughtfulfeedbackonthebroader
deeprepresentationlearningbytrainingmultimodalDeep
impacts section of the paper. We are also grateful to the
BoltzmannMachinesontopoflow-levelimageandtexttag
AccelerationandSupercomputingteamsatOpenAIfortheir
features. MorerecentworkinspiringCLIPisdescribedin
criticalworkonsoftwareandhardwareinfrastructurethis
theIntroduction.
projectused. Finally,we’dalsoliketothankthedevelopers
Learningfromcollectionsofinternetimagesiscommonly ofthemanysoftwarepackagesusedthroughoutthisproject
investigatedinweblysupervisedlearningwithFergusetal. including,butnotlimited,toNumpy(Harrisetal.,2020),
(2005)demonstratingtheabilitytotraincompetitivecom- SciPy (Virtanen et al., 2020), ftfy (Speer, 2019), Tensor-
putervisionclassifiersbytreatingimagesearchenginere- Flow (Abadi et al., 2016), PyTorch (Paszke et al., 2019),
sultsassupervision. Ofthislineofwork,LearningEvery- pandas(pandasdevelopmentteam,2020),andscikit-learn
thing about Anything: Webly-Supervised Visual Concept (Pedregosaetal.,2011).
Learning(Divvalaetal.,2014)hasanotablysimilarambi-
tionandgoalasCLIP.
References
Developments in zero-shot computer vision (Larochelle
Abadi,M.,Barham,P.,Chen,J.,Chen,Z.,Davis,A.,Dean,
etal.,2008;Lampertetal.,2009)wereessentialforCLIP.
J.,Devin,M.,Ghemawat,S.,Irving,G.,Isard,M.,etal.
Socheretal.(2013a)demonstratedthatconnectingimage
Tensorflow:Asystemforlarge-scalemachinelearning.In
andlanguagerepresentationsenabledzero-shottransferto
12th{USENIX}symposiumonoperatingsystemsdesign
unseen classes on CIFAR10 and Frome et al. (2013) im-
andimplementation({OSDI}16),pp.265–283,2016.
proved and scaled this finding to ImageNet. The idea of
generatingaclassifierfromnaturallanguagedatesbackto
Alayrac,J.-B.,Recasens,A.,Schneider,R.,Arandjelovic´,

LearningTransferableVisualModelsFromNaturalLanguageSupervision
R.,Ramapuram,J.,DeFauw,J.,Smaira,L.,Dieleman,S., Carreira,J.,Noland,E.,Hillier,C.,andZisserman,A. A
andZisserman,A. Self-supervisedmultimodalversatile shortnoteonthekinetics-700humanactiondataset.arXiv
networks. arXivpreprintarXiv:2006.16228,2020. preprintarXiv:1907.06987,2019.
Alcorn,M.A.,Li,Q.,Gong,Z.,Wang,C.,Mai,L.,Ku,W.- Chen, T., Kornblith, S., Swersky, K., Norouzi, M., and
S.,andNguyen,A. Strike(with)apose: Neuralnetworks Hinton,G. Bigself-supervisedmodelsarestrongsemi-
areeasilyfooledbystrangeposesoffamiliarobjects. In supervised learners. arXiv preprint arXiv:2006.10029,
| ProceedingsoftheIEEEConferenceonComputerVision |     |     |     | 2020a. |     |     |     |     |
| ---------------------------------------------- | --- | --- | --- | ------ | --- | --- | --- | --- |
andPatternRecognition,pp.4845–4854,2019.
|     |     |     |     | Chen, X., | Fan, H., | Girshick, R., | and He, K. | Improved |
| --- | --- | --- | --- | --------- | -------- | ------------- | ---------- | -------- |
Assiri, Y. Stochastic optimization of plain convolutional baselines with momentum contrastive learning. arXiv
neural networks with simple methods. arXiv preprint preprintarXiv:2003.04297,2020b.
arXiv:2001.08856,2020.
Chen,Y.-C.,Li,L.,Yu,L.,Kholy,A.E.,Ahmed,F.,Gan,Z.,
Barbu,A.,Mayo,D.,Alverio,J.,Luo,W.,Wang,C.,Gut- Cheng,Y.,andLiu,J. Uniter: Learninguniversalimage-
freund, D., Tenenbaum, J., and Katz, B. Objectnet: A textrepresentations. arXivpreprintarXiv:1909.11740,
| large-scale | bias-controlled | dataset for | pushing the lim- |     |     |     |     |     |
| ----------- | --------------- | ----------- | ---------------- | --- | --- | --- | --- | --- |
2019.
| itsofobjectrecognitionmodels. |     | InAdvancesinNeural |     |     |     |     |     |     |
| ----------------------------- | --- | ------------------ | --- | --- | --- | --- | --- | --- |
InformationProcessingSystems,pp.9453–9463,2019. Cheng,G.,Han,J.,andLu,X. Remotesensingimagescene
|           |                |                    |        | classification: | Benchmarkandstateoftheart. |     |     | Proceed- |
| --------- | -------------- | ------------------ | ------ | --------------- | -------------------------- | --- | --- | -------- |
| Bechmann, | A. and Bowker, | G. C. Unsupervised | by any |                 |                            |     |     |          |
ingsoftheIEEE,105(10):1865–1883,2017.
| othername: | Hiddenlayersofknowledgeproductionin |     |     |     |     |     |     |     |
| ---------- | ----------------------------------- | --- | --- | --- | --- | --- | --- | --- |
artificialintelligenceonsocialmedia.BigData&Society, Church, K. W. and Hanks, P. Word association norms,
|                       |     |               |               | mutual | information, | and lexicography. | Computational |     |
| --------------------- | --- | ------------- | ------------- | ------ | ------------ | ----------------- | ------------- | --- |
| 6(1):205395171881956, |     | January 2019. | doi: 10.1177/ |        |              |                   |               |     |
URLhttps://www.
2053951718819569. URL https://doi.org/10. Linguistics,16(1):22–29,1990.
| 1177/2053951718819569. |          |       |              | aclweb.org/anthology/J90-1003. |             |             |             |            |
| ---------------------- | -------- | ----- | ------------ | ------------------------------ | ----------- | ----------- | ----------- | ---------- |
|                        |          |       |              | Coates,                        | A., Ng, A., | and Lee, H. | An analysis | of single- |
| Blaise Aguera          | y Arcas, | M. M. | and Todorov, |                                |             |             |             |            |
A. Physiognomy’s new clothes. 2017. layernetworksinunsupervisedfeaturelearning. InPro-
URL https://medium.com/@blaisea/ ceedings of the fourteenth international conference on
artificialintelligenceandstatistics,pp.215–223,2011.
physiognomys-new-clothes-f2d4b59fdd6a.
Bolukbasi,T.,Chang,K.-W.,Zou,J.Y.,Saligrama,V.,and Crawford, K. The trouble with bias. NIPS 2017
Kalai,A.T. Manistocomputerprogrammeraswoman Keynote,2017.URLhttps://www.youtube.com/
watch?v=fMym_BKWQzk.
| istohomemaker? | debiasingwordembeddings. |     | Advances |     |     |     |     |     |
| -------------- | ------------------------ | --- | -------- | --- | --- | --- | --- | --- |
inneuralinformationprocessingsystems,29:4349–4357,
| 2016. |     |     |     | Dai,A.M.andLe,Q.V.Semi-supervisedsequencelearning. |           |             |            |          |
| ----- | --- | --- | --- | -------------------------------------------------- | --------- | ----------- | ---------- | -------- |
|       |     |     |     | In Advances                                        | in neural | information | processing | systems, |
Bowker,G.C.andStar,S.L. Sortingthingsout: Classifica- pp.3079–3087,2015.
| tionanditsconsequences. |     | MITpress,2000. |     |          |             |               |            |          |
| ----------------------- | --- | -------------- | --- | -------- | ----------- | ------------- | ---------- | -------- |
|                         |     |                |     | D’Amour, | A., Heller, | K., Moldovan, | D., Adlam, | B., Ali- |
Brown,T.B.,Mann,B.,Ryder,N.,Subbiah,M.,Kaplan, panahi,B.,Beutel,A.,Chen,C.,Deaton,J.,Eisenstein,
J.,Dhariwal,P.,Neelakantan,A.,Shyam,P.,Sastry,G., J., Hoffman, M. D., et al. Underspecification presents
Askell,A.,etal. Languagemodelsarefew-shotlearners. challenges for credibility in modern machine learning.
arXivpreprintarXiv:2005.14165,2020. arXivpreprintarXiv:2011.03395,2020.
Browne,S. DarkMatters: SurveillanceofBlackness. Duke Deng, J., Dong, W., Socher, R., Li, L.-J., Li, K., andFei-
UniversityPress,2015. Fei, L. ImageNet: A Large-Scale Hierarchical Image
|                   |     |                       |             | Database. | InCVPR09,2009. |     |     |     |
| ----------------- | --- | --------------------- | ----------- | --------- | -------------- | --- | --- | --- |
| BulentSariyildiz, | M., | Perez, J., andLarlus, | D. Learning |           |                |     |     |     |
visual representations with caption annotations. arXiv Deng, J., Berg, A. C., Satheesh, S., Su, H., Khosla, A.,
e-prints,pp.arXiv–2008,2020. andFei-Fei,L. Ilsvrc2012,2012. URLhttp://www.
image-net.org/challenges/LSVRC/2012/.
| Buolamwini, | J. and Gebru, | T. Gender | shades: Intersec- |     |     |     |     |     |
| ----------- | ------------- | --------- | ----------------- | --- | --- | --- | --- | --- |
tionalaccuracydisparitiesincommercialgenderclassi- Desai, K. and Johnson, J. Virtex: Learning visual rep-
fication. InConferenceonfairness,accountabilityand resentations from textual annotations. arXiv preprint
| transparency,pp.77–91,2018. |     |     |     | arXiv:2006.06666,2020. |     |     |     |     |
| --------------------------- | --- | --- | --- | ---------------------- | --- | --- | --- | --- |

LearningTransferableVisualModelsFromNaturalLanguageSupervision
Devlin,J.,Chang,M.-W.,Lee,K.,andToutanova,K. Bert: biasedtowardstexture;increasingshapebiasimprovesac-
Pre-training of deep bidirectional transformers for lan- curacyandrobustness. arXivpreprintarXiv:1811.12231,
| guageunderstanding. |     | arXivpreprintarXiv:1810.04805, |     |     |     | 2018. |     |     |     |     |     |     |
| ------------------- | --- | ------------------------------ | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- |
2018.
|     |     |     |     |     |     | Goodfellow, | I. J., Erhan, | D., | Carrier, | P. L., | Courville, | A., |
| --- | --- | --- | --- | --- | --- | ----------- | ------------- | --- | -------- | ------ | ---------- | --- |
Divvala, S. K., Farhadi, A., and Guestrin, C. Learning Mirza,M.,Hamner,B.,Cukierski,W.,Tang,Y.,Thaler,
| everythingaboutanything: |     |     | Webly-supervisedvisualcon- |     |     |                    |     |                                  |     |     |     |     |
| ------------------------ | --- | --- | -------------------------- | --- | --- | ------------------ | --- | -------------------------------- | --- | --- | --- | --- |
|                          |     |     |                            |     |     | D.,Lee,D.-H.,etal. |     | Challengesinrepresentationlearn- |     |     |     |     |
cept learning. In Proceedings of the IEEE Conference ing: Areportonthreemachinelearningcontests. Neural
onComputerVisionandPatternRecognition,pp.3270– Networks,64:59–63,2015.
3277,2014.
|     |     |     |     |     |     | Google. | Google cloud | api: | Celebrity | recognition. |     | URL |
| --- | --- | --- | --- | --- | --- | ------- | ------------ | ---- | --------- | ------------ | --- | --- |
Dodge,S.andKaram,L. Astudyandcomparisonofhuman https://cloud.google.com/vision/docs/
anddeeplearningrecognitionperformanceundervisual
celebrity-recognition.
| distortions. | In  | 2017 26th | international | conference | on  |     |     |     |     |     |     |     |
| ------------ | --- | --------- | ------------- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
computercommunicationandnetworks(ICCCN),pp.1– Grill, J.-B., Strub, F., Altche´, F., Tallec, C., Richemond,
7.IEEE,2017. P.H., Buchatskaya, E., Doersch, C., Pires, B.A., Guo,
|              |     |            |             |                  |     | Z.D.,Azar,M.G.,etal.                  |     | Bootstrapyourownlatent: |     |     |               | A   |
| ------------ | --- | ---------- | ----------- | ---------------- | --- | ------------------------------------- | --- | ----------------------- | --- | --- | ------------- | --- |
| Dosovitskiy, | A., | Beyer, L., | Kolesnikov, | A., Weissenborn, |     |                                       |     |                         |     |     |               |     |
|              |     |            |             |                  |     | newapproachtoself-supervisedlearning. |     |                         |     |     | arXivpreprint |     |
D.,Zhai,X.,Unterthiner,T.,Dehghani,M.,Minderer,M.,
arXiv:2006.07733,2020.
| Heigold,G.,Gelly,S.,etal. |     |     | Animageisworth16x16 |     |     |     |     |     |     |     |     |     |
| ------------------------- | --- | --- | ------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
words:Transformersforimagerecognitionatscale.arXiv
Harris,C.R.,Millman,K.J.,vanderWalt,S.J.,Gommers,
preprintarXiv:2010.11929,2020. R.,Virtanen,P.,Cournapeau,D.,Wieser,E.,Taylor,J.,
Berg,S.,Smith,N.J.,Kern,R.,Picus,M.,Hoyer,S.,van
| Elhoseiny,M.,Saleh,B.,andElgammal,A. |     |     |     | Writeaclassi- |     |     |     |     |     |     |     |     |
| ------------------------------------ | --- | --- | --- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- |
Kerkwijk,M.H.,Brett,M.,Haldane,A.,Ferna´ndezdel
fier: Zero-shotlearningusingpurelytextualdescriptions.
|     |     |     |     |     |     | R´ıo, J., | Wiebe, M., | Peterson, | P., | Ge´rard-Marchant, |     | P., |
| --- | --- | --- | --- | --- | --- | --------- | ---------- | --------- | --- | ----------------- | --- | --- |
InProceedingsoftheIEEEInternationalConferenceon
|     |     |     |     |     |     | Sheppard, | K., Reddy, | T., | Weckesser, |     | W., Abbasi, | H., |
| --- | --- | --- | --- | --- | --- | --------- | ---------- | --- | ---------- | --- | ----------- | --- |
ComputerVision,pp.2584–2591,2013.
|     |     |     |     |     |     | Gohlke, | C., and Oliphant, |     | T. E. | Array | programming |     |
| --- | --- | --- | --- | --- | --- | ------- | ----------------- | --- | ----- | ----- | ----------- | --- |
Fergus,R.,Fei-Fei,L.,Perona,P.,andZisserman,A. Learn- withNumPy. Nature,585:357–362,2020. doi: 10.1038/
| ing object | categories |     | from google’s | image | search. In | s41586-020-2649-2. |     |     |     |     |     |     |
| ---------- | ---------- | --- | ------------- | ----- | ---------- | ------------------ | --- | --- | --- | --- | --- | --- |
TenthIEEEInternationalConferenceonComputerVision
|           |        |           |     |                |       | Hays,J.andEfros,A.A. |        | Im2gps: |        | estimatinggeographic |      |         |
| --------- | ------ | --------- | --- | -------------- | ----- | -------------------- | ------ | ------- | ------ | -------------------- | ---- | ------- |
| (ICCV’05) | Volume | 1, volume | 2,  | pp. 1816–1823. | IEEE, |                      |        |         |        |                      |      |         |
| 2005.     |        |           |     |                |       | information          | from a | single  | image. | In 2008              | ieee | confer- |
enceoncomputervisionandpatternrecognition,pp.1–8.
Frome,A.,Corrado,G.S.,Shlens,J.,Bengio,S.,Dean,J.,
IEEE,2008.
| Ranzato, | M., and | Mikolov, | T. Devise: | A   | deep visual- |     |     |     |     |     |     |     |
| -------- | ------- | -------- | ---------- | --- | ------------ | --- | --- | --- | --- | --- | --- | --- |
semanticembeddingmodel. InAdvancesinneuralinfor- He, K., Zhang, X., Ren, S., and Sun, J. Delving deep
|     |     |     |     |     |     | intorectifiers: | Surpassinghuman-levelperformanceon |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --------------- | ---------------------------------- | --- | --- | --- | --- | --- |
mationprocessingsystems,pp.2121–2129,2013.
|     |     |     |     |     |     | imagenetclassification. |     | InProceedingsoftheIEEEinter- |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ----------------------- | --- | ---------------------------- | --- | --- | --- | --- |
Gan,Z.,Chen,Y.-C.,Li,L.,Zhu,C.,Cheng,Y.,andLiu,J. nationalconferenceoncomputervision,pp.1026–1034,
| Large-scaleadversarialtrainingforvision-and-language |     |     |     |     |     | 2015. |     |     |     |     |     |     |
| ---------------------------------------------------- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- | --- | --- |
representationlearning.arXivpreprintarXiv:2006.06195,
| 2020.                      |     |     |                       |     |     | He,K.,Zhang,X.,Ren,S.,andSun,J. |     |     |                        | Deepresiduallearn- |     |     |
| -------------------------- | --- | --- | --------------------- | --- | --- | ------------------------------- | --- | --- | ---------------------- | ------------------ | --- | --- |
|                            |     |     |                       |     |     | ingforimagerecognition.         |     |     | InProceedingsoftheIEEE |                    |     |     |
| Gao,T.,Fisch,A.,andChen,D. |     |     | Makingpre-trainedlan- |     |     |                                 |     |     |                        |                    |     |     |
conferenceoncomputervisionandpatternrecognition,
| guage | models | better few-shot | learners. | arXiv | preprint |     |     |     |     |     |     |     |
| ----- | ------ | --------------- | --------- | ----- | -------- | --- | --- | --- | --- | --- | --- | --- |
pp.770–778,2016a.
arXiv:2012.15723,2020.
|     |     |     |     |     |     | He,K.,Zhang,X.,Ren,S.,andSun,J. |     |     |     | Deepresiduallearn- |     |     |
| --- | --- | --- | --- | --- | --- | ------------------------------- | --- | --- | --- | ------------------ | --- | --- |
https://www.
| Garvie, | C., May | 2019. | URL |     |     |                         |     |     |                        |     |     |     |
| ------- | ------- | ----- | --- | --- | --- | ----------------------- | --- | --- | ---------------------- | --- | --- | --- |
|         |         |       |     |     |     | ingforimagerecognition. |     |     | InProceedingsoftheIEEE |     |     |     |
flawedfacedata.com/.
conferenceoncomputervisionandpatternrecognition,
Geiger, A., Lenz, P., and Urtasun, R. Are we ready for pp.770–778,2016b.
| autonomousdriving? |     | thekittivisionbenchmarksuite. |     |     | In  |         |              |          |     |               |     |        |
| ------------------ | --- | ----------------------------- | --- | --- | --- | ------- | ------------ | -------- | --- | ------------- | --- | ------ |
|                    |     |                               |     |     |     | He, K., | Fan, H., Wu, | Y., Xie, | S., | and Girshick, |     | R. Mo- |
ConferenceonComputerVisionandPatternRecognition
mentumcontrastforunsupervisedvisualrepresentation
(CVPR),2012.
|     |     |     |     |     |     | learning. | InProceedingsoftheIEEE/CVFConference |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --------- | ------------------------------------ | --- | --- | --- | --- | --- |
Geirhos,R.,Rubisch,P.,Michaelis,C.,Bethge,M.,Wich- onComputerVisionandPatternRecognition,pp.9729–
| mann,F.A.,andBrendel,W. |     |     | Imagenet-trainedcnnsare |     |     | 9738,2020. |     |     |     |     |     |     |
| ----------------------- | --- | --- | ----------------------- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- |

LearningTransferableVisualModelsFromNaturalLanguageSupervision
He,T.,Zhang,Z.,Zhang,H.,Zhang,Z.,Xie,J.,andLi,M. visual reasoning. In Proceedings of the IEEE Confer-
Bagoftricksforimageclassificationwithconvolutional ence on Computer Vision and Pattern Recognition, pp.
| neuralnetworks. | InProceedingsoftheIEEEConference |     |     |     | 2901–2910,2017. |     |     |     |     |     |     |     |
| --------------- | -------------------------------- | --- | --- | --- | --------------- | --- | --- | --- | --- | --- | --- | --- |
onComputerVisionandPatternRecognition,pp.558–
Joulin,A.,VanDerMaaten,L.,Jabri,A.,andVasilache,N.
567,2019.
|     |     |     |     |     | Learning | visual | features |     | from large | weakly | supervised |     |
| --- | --- | --- | --- | --- | -------- | ------ | -------- | --- | ---------- | ------ | ---------- | --- |
Helber,P.,Bischke,B.,Dengel,A.,andBorth,D. Eurosat: data. InEuropeanConferenceonComputerVision,pp.
A novel dataset and deep learning benchmark for land 67–84.Springer,2016.
| use and | land cover | classification. | IEEE Journal | of Se- |     |     |     |     |     |     |     |     |
| ------- | ---------- | --------------- | ------------ | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
lectedTopicsinAppliedEarthObservationsandRemote Kalfaoglu,M.,Kalkan,S.,andAlatan,A.A. Latetemporal
|     |     |     |     |     | modeling | in  | 3d cnn | architectures |     | with | bert for | action |
| --- | --- | --- | --- | --- | -------- | --- | ------ | ------------- | --- | ---- | -------- | ------ |
Sensing,12(7):2217–2226,2019.
|     |     |     |     |     | recognition. |     | arXivpreprintarXiv:2008.01232,2020. |     |     |     |     |     |
| --- | --- | --- | --- | --- | ------------ | --- | ----------------------------------- | --- | --- | --- | --- | --- |
Henaff,O.Data-efficientimagerecognitionwithcontrastive
|                   |     |                                |     |     | Kaplan, | J., McCandlish, |     | S., | Henighan, | T., | Brown, | T. B., |
| ----------------- | --- | ------------------------------ | --- | --- | ------- | --------------- | --- | --- | --------- | --- | ------ | ------ |
| predictivecoding. |     | InInternationalConferenceonMa- |     |     |         |                 |     |     |           |     |        |        |
chineLearning,pp.4182–4192.PMLR,2020. Chess,B.,Child,R.,Gray,S.,Radford,A.,Wu,J.,and
|     |     |     |     |     | Amodei, | D.  | Scaling | laws | for neural | language |     | models. |
| --- | --- | --- | --- | --- | ------- | --- | ------- | ---- | ---------- | -------- | --- | ------- |
Hendrycks,D.andGimpel,K. Gaussianerrorlinearunits arXivpreprintarXiv:2001.08361,2020.
(gelus). arXivpreprintarXiv:1606.08415,2016.
|     |     |     |     |     | Keyes,O. | Themisgenderingmachines: |     |     |     | Trans/hciimplica- |     |     |
| --- | --- | --- | --- | --- | -------- | ------------------------ | --- | --- | --- | ----------------- | --- | --- |
Hendrycks,D.,Liu,X.,Wallace,E.,Dziedzic,A.,Krishnan, tionsofautomaticgenderrecognition. Proceedingsofthe
R.,andSong,D. Pretrainedtransformersimproveout-of- ACMonHuman-ComputerInteraction,2(CSCW):1–22,
| distributionrobustness. |     | arXivpreprintarXiv:2004.06100, |     |     | 2018. |     |     |     |     |     |     |     |
| ----------------------- | --- | ------------------------------ | --- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |
2020.
Kiela,D.,Firooz,H.,Mohan,A.,Goswami,V.,Singh,A.,
Hermann,K.M.,Hill,F.,Green,S.,Wang,F.,Faulkner,R., Ringshia, P., and Testuggine, D. The hateful memes
Soyer,H.,Szepesvari,D.,Czarnecki,W.M.,Jaderberg, challenge: Detectinghatespeechinmultimodalmemes.
M.,Teplyashin,D.,etal. Groundedlanguagelearningin arXivpreprintarXiv:2005.04790,2020.
| asimulated3dworld. |     | arXivpreprintarXiv:1706.06551, |     |     |             |     |        |     |           |             |     |       |
| ------------------ | --- | ------------------------------ | --- | --- | ----------- | --- | ------ | --- | --------- | ----------- | --- | ----- |
|                    |     |                                |     |     | Kolesnikov, | A., | Beyer, | L., | Zhai, X., | Puigcerver, | J., | Yung, |
2017.
|     |     |     |     |     | J., Gelly, | S., | and Houlsby, |     | N. Large | scale | learning | of  |
| --- | --- | --- | --- | --- | ---------- | --- | ------------ | --- | -------- | ----- | -------- | --- |
Hestness,J.,Narang,S.,Ardalani,N.,Diamos,G.,Jun,H., generalvisualrepresentationsfortransfer. arXivpreprint
Kianinejad,H.,Patwary,M.,Ali,M.,Yang,Y.,andZhou, arXiv:1912.11370,2019.
Y.Deeplearningscalingispredictable,empirically.arXiv
|     |     |     |     |     | Kornblith,S.,Shlens,J.,andLe,Q.V. |     |     |     |     | Dobetterimagenet |     |     |
| --- | --- | --- | --- | --- | --------------------------------- | --- | --- | --- | --- | ---------------- | --- | --- |
preprintarXiv:1712.00409,2017.
|     |     |     |     |     | models | transfer | better? |     | In Proceedings |     | of the | IEEE |
| --- | --- | --- | --- | --- | ------ | -------- | ------- | --- | -------------- | --- | ------ | ---- |
HongsuckSeo,P.,Weyand,T.,Sim,J.,andHan,B. Cplanet: conferenceoncomputervisionandpatternrecognition,
Enhancingimagegeolocalizationbycombinatorialparti- pp.2661–2671,2019.
| tioningofmaps. | InProceedingsoftheEuropeanConfer- |     |     |     |          |          |     |        |              |     |           |     |
| -------------- | --------------------------------- | --- | --- | --- | -------- | -------- | --- | ------ | ------------ | --- | --------- | --- |
|                |                                   |     |     |     | Krishna, | R., Zhu, | Y., | Groth, | O., Johnson, |     | J., Hata, | K., |
enceonComputerVision(ECCV),pp.536–551,2018.
Kravitz,J.,Chen,S.,Kalantidis,Y.,Li,L.-J.,Shamma,
Howard, J. and Ruder, S. Universal language model D.A.,etal. Visualgenome: Connectinglanguageand
fine-tuning for text classification. arXiv preprint visionusingcrowdsourceddenseimageannotations. In-
arXiv:1801.06146,2018. ternational journal of computer vision, 123(1):32–73,
2017.
| Ioffe,S.andSzegedy,C. |     | Batchnormalization:Accelerating |     |     |     |     |     |     |     |     |     |     |
| --------------------- | --- | ------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
deepnetworktrainingbyreducinginternalcovariateshift. Ka¨rkka¨inen,K.andJoo,J. Fairface: Faceattributedataset
arXivpreprintarXiv:1502.03167,2015.
forbalancedrace,gender,andage,2019.
Jaderberg,M.,Simonyan,K.,Vedaldi,A.,andZisserman, Lake,B.M.,Ullman,T.D.,Tenenbaum,J.B.,andGersh-
A. Deepstructuredoutputlearningforunconstrainedtext man, S.J. Buildingmachinesthatlearnandthinklike
| recognition. | arXivpreprintarXiv:1412.5903,2014. |     |     |     | people,2016. |     |     |     |     |     |     |     |
| ------------ | ---------------------------------- | --- | --- | --- | ------------ | --- | --- | --- | --- | --- | --- | --- |
Jaderberg,M.,Simonyan,K.,Zisserman,A.,etal. Spatial Lampert,C.H.,Nickisch,H.,andHarmeling,S. Learning
transformernetworks. Advancesinneuralinformation todetectunseenobjectclassesbybetween-classattribute
processingsystems,28:2017–2025,2015. transfer. In2009IEEEConferenceonComputerVision
andPatternRecognition,pp.951–958.IEEE,2009.
Johnson,J.,Hariharan,B.,vanderMaaten,L.,Fei-Fei,L.,
LawrenceZitnick, C., andGirshick, R. Clevr: Adiag- Larochelle,H.,Erhan,D.,andBengio,Y.Zero-datalearning
| nosticdatasetforcompositionallanguageandelementary |     |     |     |     | ofnewtasks. |     | 2008. |     |     |     |     |     |
| -------------------------------------------------- | --- | --- | --- | --- | ----------- | --- | ----- | --- | --- | --- | --- | --- |

LearningTransferableVisualModelsFromNaturalLanguageSupervision
LeCun, Y. The mnist database of handwritten digits. Miech,A.,Zhukov,D.,Alayrac,J.-B.,Tapaswi,M.,Laptev,
http://yann.lecun.com/exdb/mnist/. I.,andSivic,J. Howto100m: Learningatext-videoem-
beddingbywatchinghundredmillionnarratedvideoclips.
| Lei Ba, J., | Swersky, | K., | Fidler, | S., et | al. Predicting | deep |     |     |     |     |     |
| ----------- | -------- | --- | ------- | ------ | -------------- | ---- | --- | --- | --- | --- | --- |
InProceedingsoftheIEEEinternationalconferenceon
| zero-shot | convolutional |     | neural | networks | using | textual |     |     |     |     |     |
| --------- | ------------- | --- | ------ | -------- | ----- | ------- | --- | --- | --- | --- | --- |
computervision,pp.2630–2640,2019.
| descriptions. |     | InProceedingsoftheIEEEInternational |     |     |     |     |     |     |     |     |     |
| ------------- | --- | ----------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
ConferenceonComputerVision,pp.4247–4255,2015. Miech,A.,Alayrac,J.-B.,Laptev,I.,Sivic,J.,andZisser-
|     |     |     |     |     |     |     | man,A. | Rareact: | Avideodatasetofunusualinteractions. |     |     |
| --- | --- | --- | --- | --- | --- | --- | ------ | -------- | ----------------------------------- | --- | --- |
Li,A.,Jabri,A.,Joulin,A.,andvanderMaaten,L.Learning
arXivpreprintarXiv:2008.01018,2020a.
|        |         |      |           |     | Proceedings | of the |     |     |     |     |     |
| ------ | ------- | ---- | --------- | --- | ----------- | ------ | --- | --- | --- | --- | --- |
| visual | n-grams | from | web data. | In  |             |        |     |     |     |     |     |
IEEEInternationalConferenceonComputerVision,pp. Miech,A.,Alayrac,J.-B.,Smaira,L.,Laptev,I.,Sivic,J.,
4183–4192,2017.
andZisserman,A.End-to-endlearningofvisualrepresen-
|               |     |       |     |       |         |           | tationsfromuncuratedinstructionalvideos. |     |     |     | InProceed- |
| ------------- | --- | ----- | --- | ----- | ------- | --------- | ---------------------------------------- | --- | --- | --- | ---------- |
| Li, G., Duan, | N., | Fang, | Y., | Gong, | M., and | Jiang, D. |                                          |     |     |     |            |
ingsoftheIEEE/CVFConferenceonComputerVision
Unicoder-vl:Auniversalencoderforvisionandlanguage
andPatternRecognition,pp.9879–9889,2020b.
| bycross-modalpre-training. |     |     |     | 2020a. |     |     |             |          |                             |     |      |
| -------------------------- | --- | --- | --- | ------ | --- | --- | ----------- | -------- | --------------------------- | --- | ---- |
|                            |     |     |     |        |     |     | Miller,G.A. | Wordnet: | alexicaldatabaseforenglish. |     | Com- |
Li,X.,Yin,X.,Li,C.,Hu,X.,Zhang,P.,Zhang,L.,Wang,
municationsoftheACM,38(11):39–41,1995.
| L., Hu, | H., Dong, |     | L., Wei, | F., et | al. Oscar: | Object- |     |     |     |     |     |
| ------- | --------- | --- | -------- | ------ | ---------- | ------- | --- | --- | --- | --- | --- |
semanticsalignedpre-trainingforvision-languagetasks. Miller,J.,Krauth,K.,Recht,B.,andSchmidt,L. Theeffect
arXivpreprintarXiv:2004.06165,2020b.
ofnaturaldistributionshiftonquestionansweringmodels.
arXivpreprintarXiv:2004.14444,2020.
Lin,T.-Y.,Maire,M.,Belongie,S.,Hays,J.,Perona,P.,Ra-
| manan,D.,Dolla´r,P.,andZitnick,C.L. |     |     |     |                        | Microsoftcoco: |     |                                     |     |     |                   |     |
| ----------------------------------- | --- | --- | --- | ---------------------- | -------------- | --- | ----------------------------------- | --- | --- | ----------------- | --- |
|                                     |     |     |     |                        |                |     | Mishra,A.,Alahari,K.,andJawahar,C.  |     |     | Scenetextrecogni- |     |
| Commonobjectsincontext.             |     |     |     | InEuropeanconferenceon |                |     |                                     |     |     |                   |     |
|                                     |     |     |     |                        |                |     | tionusinghigherorderlanguagepriors. |     |     | 2012.             |     |
computervision,pp.740–755.Springer,2014.
|         |        |     |               |     |          |         | Mori,Y.,Takahashi,H.,andOka,R. |     |     | Image-to-wordtrans- |     |
| ------- | ------ | --- | ------------- | --- | -------- | ------- | ------------------------------ | --- | --- | ------------------- | --- |
| Linzen, | T. How | can | we accelerate |     | progress | towards |                                |     |     |                     |     |
formationbasedondividingandvectorquantizingimages
| human-like | linguistic |     | generalization? |     | arXiv | preprint |            |                |     |     |     |
| ---------- | ---------- | --- | --------------- | --- | ----- | -------- | ---------- | -------------- | --- | --- | --- |
|            |            |     |                 |     |       |          | withwords. | Citeseer,1999. |     |     |     |
arXiv:2005.00955,2020.
|                                          |        |              |     |                   |     |         | Muller-Budack,E.,Pustu-Iren,K.,andEwerth,R. |            |                            |                      | Geolo- |
| ---------------------------------------- | ------ | ------------ | --- | ----------------- | --- | ------- | ------------------------------------------- | ---------- | -------------------------- | -------------------- | ------ |
| Lippe, P.,                               | Holla, | N., Chandra, |     | S., Rajamanickam, |     | S., An- |                                             |            |                            |                      |        |
|                                          |        |              |     |                   |     |         | cation                                      | estimation | of photos                  | using a hierarchical | model  |
| toniou,G.,Shutova,E.,andYannakoudakis,H. |        |              |     |                   |     | Amul-   |                                             |            |                            |                      |        |
|                                          |        |              |     |                   |     |         | andsceneclassification.                     |            | InProceedingsoftheEuropean |                      |        |
timodalframeworkforthedetectionofhatefulmemes.
ConferenceonComputerVision(ECCV),pp.563–579,
arXivpreprintarXiv:2012.12871,2020.
2018.
| Liu,Z.,Luo,P.,Wang,X.,andTang,X. |     |          |          |           | Large-scaleceleb- |            |             |       |             |               |             |
| -------------------------------- | --- | -------- | -------- | --------- | ----------------- | ---------- | ----------- | ----- | ----------- | ------------- | ----------- |
|                                  |     |          |          |           |                   |            | Netzer, Y., | Wang, | T., Coates, | A., Bissacco, | A., Wu, B., |
| faces attributes                 |     | (celeba) | dataset. | Retrieved |                   | August, 15 |             |       |             |               |             |
(2018):11,2018. and Ng, A. Y. Reading digits in natural images with
|                                    |     |     |     |     |                     |     | unsupervisedfeaturelearning. |     |     | 2011. |     |
| ---------------------------------- | --- | --- | --- | --- | ------------------- | --- | ---------------------------- | --- | --- | ----- | --- |
| Lu,J.,Batra,D.,Parikh,D.,andLee,S. |     |     |     |     | Vilbert:Pretraining |     |                              |     |     |       |     |
Noble,S.U.Algorithmsofoppression:Howsearchengines
| task-agnostic      |     | visiolinguistic |                               | representations |     | for vision- |                  |     |       |     |     |
| ------------------ | --- | --------------- | ----------------------------- | --------------- | --- | ----------- | ---------------- | --- | ----- | --- | --- |
|                    |     |                 |                               |                 |     |             | reinforceracism. |     | 2018. |     |     |
| and-languagetasks. |     |                 | InAdvancesinNeuralInformation |                 |     |             |                  |     |       |     |     |
ProcessingSystems,pp.13–23,2019.
|     |     |     |     |     |     |     | Nosek,B.A.,Banaji,M.R.,andGreenwald,A.G. |     |     |     | Harvest- |
| --- | --- | --- | --- | --- | --- | --- | ---------------------------------------- | --- | --- | --- | -------- |
Lu,Z.,Xiong,X.,Li,Y.,Stroud,J.,andRoss,D.Leveraging ingimplicitgroupattitudesandbeliefsfromademonstra-
|     |     |     |     |     |     |     | tionwebsite. |     | GroupDynamics: | Theory,Research,and |     |
| --- | --- | --- | --- | --- | --- | --- | ------------ | --- | -------------- | ------------------- | --- |
weaklysuperviseddataandposerepresentationforaction
recognition, 2020. URL https://www.youtube. Practice,6(1):101,2002.
com/watch?v=KOQFxbPPLOE&t=1390s.
Oh,S.,Hoogs,A.,Perera,A.,Cuntoor,N.,Chen,C.-C.,Lee,
Mahajan,D.,Girshick,R.,Ramanathan,V.,He,K.,Paluri, J.T.,Mukherjee,S.,Aggarwal,J.,Lee,H.,Davis,L.,etal.
Alarge-scalebenchmarkdatasetforeventrecognitionin
| M., Li, | Y., Bharambe, |     | A., and | van der | Maaten, | L. Ex- |     |     |     |     |     |
| ------- | ------------- | --- | ------- | ------- | ------- | ------ | --- | --- | --- | --- | --- |
ploringthelimitsofweaklysupervisedpretraining. In surveillancevideo. InCVPR2011,pp.3153–3160.IEEE,
| ProceedingsoftheEuropeanConferenceonComputer |     |     |     |     |     |     | 2011. |     |     |     |     |
| -------------------------------------------- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --- |
Vision(ECCV),pp.181–196,2018.
Oliver,A.,Odena,A.,Raffel,C.A.,Cubuk,E.D.,andGood-
McCann,B.,Keskar,N.S.,Xiong,C.,andSocher,R. The fellow,I. Realisticevaluationofdeepsemi-supervised
naturallanguagedecathlon: Multitasklearningasques- learningalgorithms. Advancesinneuralinformationpro-
tionanswering. arXivpreprintarXiv:1806.08730,2018. cessingsystems,31:3235–3246,2018.

LearningTransferableVisualModelsFromNaturalLanguageSupervision
pandas development team, T. pandas-dev/pandas: Pan- Raji, I. D., Gebru, T., Mitchell, M., Buolamwini, J., Lee,
das, February 2020. URL https://doi.org/10. J.,andDenton,E. Savingface: Investigatingtheethical
5281/zenodo.3509134.
concernsoffacialrecognitionauditing,2020.
|            |              |     |            |         |          | Ramanathan, | V., | Liang, | P., and | Fei-Fei, | L. Video | event |
| ---------- | ------------ | --- | ---------- | ------- | -------- | ----------- | --- | ------ | ------- | -------- | -------- | ----- |
| Parkhi, O. | M., Vedaldi, | A., | Zisserman, | A., and | Jawahar, |             |     |        |         |          |          |       |
C.V. Catsanddogs. InIEEEConferenceonComputer understanding using natural language descriptions. In
|     |     |     |     |     |     | Proceedings | of  | the IEEE | International |     | Conference | on  |
| --- | --- | --- | --- | --- | --- | ----------- | --- | -------- | ------------- | --- | ---------- | --- |
VisionandPatternRecognition,2012.
ComputerVision,pp.905–912,2013.
| Paszke, A., | Gross, S., | Massa, | F., Lerer, | A., Bradbury, | J., |                                              |     |     |     |     |     |       |
| ----------- | ---------- | ------ | ---------- | ------------- | --- | -------------------------------------------- | --- | --- | --- | --- | --- | ----- |
|             |            |        |            |               |     | Recht,B.,Roelofs,R.,Schmidt,L.,andShankar,V. |     |     |     |     |     | Doim- |
Chanan,G.,Killeen,T.,Lin,Z.,Gimelshein,N.,Antiga,
L.,Desmaison,A.,Kopf,A.,Yang,E.,DeVito,Z.,Raison, agenetclassifiersgeneralizetoimagenet? arXivpreprint
arXiv:1902.10811,2019.
| M., Tejani,  | A., Chilamkurthy, |             | S., Steiner, | B.,        | Fang, L., |                           |     |     |     |                      |     |     |
| ------------ | ----------------- | ----------- | ------------ | ---------- | --------- | ------------------------- | --- | --- | --- | -------------------- | --- | --- |
| Bai, J., and | Chintala,         | S. Pytorch: | An           | imperative | style,    |                           |     |     |     |                      |     |     |
|              |                   |             |              |            |           | Salimans,T.andKingma,D.P. |     |     |     | Weightnormalization: |     | A   |
high-performancedeeplearninglibrary. InWallach,H., simplereparameterizationtoacceleratetrainingofdeep
Larochelle,H.,Beygelzimer,A.,d'Alche´-Buc,F.,Fox,E.,
|     |     |     |     |     |     | neuralnetworks. |     | InAdvancesinneuralinformationpro- |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --------------- | --- | --------------------------------- | --- | --- | --- | --- |
andGarnett,R.(eds.),AdvancesinNeuralInformation
cessingsystems,pp.901–909,2016.
ProcessingSystems32,pp.8024–8035,2019.
|     |     |     |     |     |     | Scheuerman,M.K.,Paul,J.M.,andBrubaker,J.R. |     |     |     |     |     | How |
| --- | --- | --- | --- | --- | --- | ------------------------------------------ | --- | --- | --- | --- | --- | --- |
Pedregosa, F., Varoquaux, G., Gramfort, A., Michel, V., computersseegender: Anevaluationofgenderclassifica-
| Thirion, | B., Grisel, | O., Blondel, | M., | Prettenhofer, | P., |                                         |     |     |     |     |             |     |
| -------- | ----------- | ------------ | --- | ------------- | --- | --------------------------------------- | --- | --- | --- | --- | ----------- | --- |
|          |             |              |     |               |     | tionincommercialfacialanalysisservices. |     |     |     |     | Proceedings |     |
Weiss,R.,Dubourg,V.,Vanderplas,J.,Passos,A.,Cour- oftheACMonHuman-ComputerInteraction,3(CSCW):
| napeau,D.,Brucher,M.,Perrot,M.,andDuchesnay,E. |         |          |            |         |     | 1–33,2019. |     |     |     |     |     |     |
| ---------------------------------------------- | ------- | -------- | ---------- | ------- | --- | ---------- | --- | --- | --- | --- | --- | --- |
| Scikit-learn:                                  | Machine | learning | in Python. | Journal | of  |            |     |     |     |     |     |     |
Schwemmer,C.,Knight,C.,Bello-Pardo,E.D.,Oklobdzija,
MachineLearningResearch,12:2825–2830,2011.
|     |     |     |     |     |     | S., Schoonvelde, |     | M., | and Lockhart, |     | J. W. Diagnosing |     |
| --- | --- | --- | --- | --- | --- | ---------------- | --- | --- | ------------- | --- | ---------------- | --- |
Pennington, J., Socher, R., and Manning, C. D. Glove: gender bias in image recognition systems. Socius, 6:
Globalvectorsforwordrepresentation. InProceedings 2378023120967171,2020.
ofthe2014conferenceonempiricalmethodsinnatural
|     |     |     |     |     |     | Sennrich,R.,Haddow,B.,andBirch,A. |     |     |     |     | Neuralmachine |     |
| --- | --- | --- | --- | --- | --- | --------------------------------- | --- | --- | --- | --- | ------------- | --- |
languageprocessing(EMNLP),pp.1532–1543,2014.
arXiv
|     |     |     |     |     |     | translation | of  | rare words | with | subword | units. |     |
| --- | --- | --- | --- | --- | --- | ----------- | --- | ---------- | ---- | ------- | ------ | --- |
Peters,M.E.,Neumann,M.,Iyyer,M.,Gardner,M.,Clark, preprintarXiv:1508.07909,2015.
| C., Lee,             | K., and | Zettlemoyer,                   | L. Deep | contextualized |     |                    |             |     |                            |     |                  |     |
| -------------------- | ------- | ------------------------------ | ------- | -------------- | --- | ------------------ | ----------- | --- | -------------------------- | --- | ---------------- | --- |
|                      |         |                                |         |                |     | Singh, A.,         | Natarajan,  | V., | Shah,                      | M., | Jiang, Y., Chen, | X., |
| wordrepresentations. |         | arXivpreprintarXiv:1802.05365, |         |                |     |                    |             |     |                            |     |                  |     |
|                      |         |                                |         |                |     | Batra,             | D., Parikh, | D., | and Rohrbach,              |     | M. Towards       | vqa |
| 2018.                |         |                                |         |                |     | modelsthatcanread. |             |     | InProceedingsoftheIEEECon- |     |                  |     |
ferenceonComputerVisionandPatternRecognition,pp.
| Qi, D., Su, | L., Song, | J., Cui, | E., Bharti, | T., and | Sacheti, |     |     |     |     |     |     |     |
| ----------- | --------- | -------- | ----------- | ------- | -------- | --- | --- | --- | --- | --- | --- | --- |
8317–8326,2019.
| A. Imagebert: |     | Cross-modal | pre-training | with | large- |     |     |     |     |     |     |     |
| ------------- | --- | ----------- | ------------ | ---- | ------ | --- | --- | --- | --- | --- | --- | --- |
arXivpreprint
scaleweak-supervisedimage-textdata. Socher,R.,Ganjoo,M.,Manning,C.D.,andNg,A. Zero-
arXiv:2001.07966,2020. shotlearningthroughcross-modaltransfer. InAdvances
inneuralinformationprocessingsystems,pp.935–943,
| Quattoni,A.,Collins,M.,andDarrell,T. |     |     |     | Learningvisual |     |     |     |     |     |     |     |     |
| ------------------------------------ | --- | --- | --- | -------------- | --- | --- | --- | --- | --- | --- | --- | --- |
2013a.
representationsusingimageswithcaptions.In2007IEEE
ConferenceonComputerVisionandPatternRecognition, Socher, R., Perelygin, A., Wu, J., Chuang, J., Manning,
pp.1–8.IEEE,2007. C.D.,Ng,A.Y.,andPotts,C. Recursivedeepmodelsfor
|     |     |     |     |     |     | semanticcompositionalityoverasentimenttreebank. |     |     |     |     |     | In  |
| --- | --- | --- | --- | --- | --- | ----------------------------------------------- | --- | --- | --- | --- | --- | --- |
Radford,A.,Narasimhan,K.,Salimans,T.,andSutskever,
Proceedingsofthe2013conferenceonempiricalmethods
I. Improvinglanguageunderstandingbygenerativepre-
innaturallanguageprocessing,pp.1631–1642,2013b.
training,2018.
|     |     |     |     |     |     | Sohn,K. | Improveddeepmetriclearningwithmulti-class |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ------- | ----------------------------------------- | --- | --- | --- | --- | --- |
Radford,A.,Wu,J.,Child,R.,Luan,D.,Amodei,D.,and
|     |     |     |     |     |     | n-pairlossobjective. |     |     | InAdvancesinneuralinformation |     |     |     |
| --- | --- | --- | --- | --- | --- | -------------------- | --- | --- | ----------------------------- | --- | --- | --- |
Sutskever,I.Languagemodelsareunsupervisedmultitask processingsystems,pp.1857–1865,2016.
| learners. | 2019. |     |     |     |     |     |     |     |     |     |     |     |
| --------- | ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Solaiman,I.,Brundage,M.,Clark,J.,Askell,A.,Herbert-
Raffel, C., Shazeer, N., Roberts, A., Lee, K., Narang, S., Voss,A.,Wu,J.,Radford,A.,Krueger,G.,Kim,J.W.,
Matena,M.,Zhou,Y.,Li,W.,andLiu,P.J. Exploring Kreps, S., McCain, M., Newhouse, A., Blazakis, J.,
thelimitsoftransferlearningwithaunifiedtext-to-text McGuffie, K., andWang, J. Releasestrategiesandthe
transformer. arXivpreprintarXiv:1910.10683,2019. socialimpactsoflanguagemodels,2019.

LearningTransferableVisualModelsFromNaturalLanguageSupervision
Soomro,K.,Zamir,A.R.,andShah,M. Ucf101: Adataset Vaswani,A.,Shazeer,N.,Parmar,N.,Uszkoreit,J.,Jones,
of 101 human actions classes from videos in the wild. L.,Gomez,A.N.,Kaiser,Ł.,andPolosukhin,I. Atten-
arXivpreprintarXiv:1212.0402,2012. tionisallyouneed. InAdvancesinneuralinformation
processingsystems,pp.5998–6008,2017.
| Speer,R. | ftfy. Zenodo,2019. |     | URLhttps://doi.org/ |     |     |     |     |     |     |     |     |
| -------- | ------------------ | --- | ------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
10.5281/zenodo.2591652. Version5.5. Veeling, B. S., Linmans, J., Winkens, J., Cohen, T., and
|                                  |     |     |     |                    |     |     | Welling,M.     | RotationequivariantCNNsfordigitalpathol- |     |     |     |
| -------------------------------- | --- | --- | --- | ------------------ | --- | --- | -------------- | ---------------------------------------- | --- | --- | --- |
| Srivastava,N.andSalakhutdinov,R. |     |     |     | Multimodallearning |     |     | ogy. June2018. |                                          |     |     |     |
| withdeepboltzmannmachines.       |     |     |     | InNIPS,2012.       |     |     |                |                                          |     |     |     |
Virtanen,P.,Gommers,R.,Oliphant,T.E.,Haberland,M.,
Stallkamp,J.,Schlipsing,M.,Salmen,J.,andIgel,C. The Reddy, T., Cournapeau, D., Burovski, E., Peterson, P.,
GermanTrafficSignRecognitionBenchmark: Amulti- Weckesser,W.,Bright,J.,vanderWalt,S.J.,Brett,M.,
classclassificationcompetition. InIEEEInternational Wilson,J.,Millman,K.J.,Mayorov,N.,Nelson,A.R.J.,
Joint Conference on Neural Networks, pp. 1453–1460, Jones, E., Kern, R., Larson, E., Carey, C. J., Polat, ˙I.,
| 2011. |     |     |     |     |     |     | Feng, Y., Moore, | E.  | W., VanderPlas, | J., | Laxalde, D., |
| ----- | --- | --- | --- | --- | --- | --- | ---------------- | --- | --------------- | --- | ------------ |
Perktold,J.,Cimrman,R.,Henriksen,I.,Quintero,E.A.,
Szegedy, C., Ioffe, S., Vanhoucke, V., and Alemi, Harris,C.R.,Archibald,A.M.,Ribeiro,A.H.,Pedregosa,
| A. Inception-v4, |     | inception-resnet |     | and | the impact |     |                                            |     |     |     |       |
| ---------------- | --- | ---------------- | --- | --- | ---------- | --- | ------------------------------------------ | --- | --- | --- | ----- |
|                  |     |                  |     |     |            |     | F.,vanMulbregt,P.,andSciPy1.0Contributors. |     |     |     | SciPy |
of residual connections on learning. arXiv preprint 1.0: FundamentalAlgorithmsforScientificComputing
arXiv:1602.07261,2016. in Python. Nature Methods, 17:261–272, 2020. doi:
10.1038/s41592-019-0686-2.
| Tan,H.andBansal,M. |     | Lxmert: |     | Learningcross-modality |     |     |     |     |     |     |     |
| ------------------ | --- | ------- | --- | ---------------------- | --- | --- | --- | --- | --- | --- | --- |
encoderrepresentationsfromtransformers.arXivpreprint Vo,N.,Jacobs,N.,andHays,J. Revisitingim2gpsinthe
| arXiv:1908.07490,2019. |     |     |     |     |     |     |     | InProceedingsoftheIEEEInterna- |     |     |     |
| ---------------------- | --- | --- | --- | --- | --- | --- | --- | ------------------------------ | --- | --- | --- |
deeplearningera.
tionalConferenceonComputerVision,pp.2621–2630,
| Tan, M.                                | and Le, Q. | V. Efficientnet: |     | Rethinking | model         |     | 2017. |     |     |     |     |
| -------------------------------------- | ---------- | ---------------- | --- | ---------- | ------------- | --- | ----- | --- | --- | --- | --- |
| scalingforconvolutionalneuralnetworks. |            |                  |     |            | arXivpreprint |     |       |     |     |     |     |
arXiv:1905.11946,2019.
|     |     |     |     |     |     |     | Wang, A., Singh, | A., Michael, | J., Hill,                    | F., Levy, | O., and |
| --- | --- | --- | --- | --- | --- | --- | ---------------- | ------------ | ---------------------------- | --------- | ------- |
|     |     |     |     |     |     |     | Bowman,S.R.      | Glue:        | Amulti-taskbenchmarkandanal- |           |         |
Taori, R., Dave, A., Shankar, V., Carlini, N., Recht, B., ysisplatformfornaturallanguageunderstanding. arXiv
| and Schmidt, | L.  | Measuring |     | robustness | to natural | dis- |     |     |     |     |     |
| ------------ | --- | --------- | --- | ---------- | ---------- | ---- | --- | --- | --- | --- | --- |
preprintarXiv:1804.07461,2018.
| tribution | shifts in | image | classification. |     | arXiv preprint |     |     |     |     |     |     |
| --------- | --------- | ----- | --------------- | --- | -------------- | --- | --- | --- | --- | --- | --- |
arXiv:2007.00644,2020. Wang,H.,Lu,P.,Zhang,H.,Yang,M.,Bai,X.,Xu,Y.,He,
|     |     |     |     |     |     |     | M.,Wang,Y.,andLiu,W. |     | Allyouneedisboundary: |     | To- |
| --- | --- | --- | --- | --- | --- | --- | -------------------- | --- | --------------------- | --- | --- |
Thomee,B.,Shamma,D.A.,Friedland,G.,Elizalde,B.,Ni, wardarbitrary-shapedtextspotting. InProceedingsofthe
K.,Poland,D.,Borth,D.,andLi,L.-J. Yfcc100m: The AAAIConferenceonArtificialIntelligence, volume34,
| newdatainmultimediaresearch. |     |     |     | Communicationsofthe |     |     |     |     |     |     |     |
| ---------------------------- | --- | --- | --- | ------------------- | --- | --- | --- | --- | --- | --- | --- |
pp.12160–12167,2020.
ACM,59(2):64–73,2016.
Weyand,T.,Kostrikov,I.,andPhilbin,J.Planet-photogeolo-
Tian,Y.,Krishnan,D.,andIsola,P. Contrastivemultiview cationwithconvolutionalneuralnetworks. InEuropean
coding. arXivpreprintarXiv:1906.05849,2019. Conference on Computer Vision, pp. 37–55. Springer,
2016.
| Tian, Y., | Wang, Y.,     | Krishnan, | D., | Tenenbaum,            | J. B., | and |                   |     |                |        |          |
| --------- | ------------- | --------- | --- | --------------------- | ------ | --- | ----------------- | --- | -------------- | ------ | -------- |
| Isola,    | P. Rethinking | few-shot  |     | image classification: |        | a   |                   |     |                |        |          |
|           |               |           |     |                       |        |     | Wu, Y., Kirillov, | A., | Massa, F., Lo, | W.-Y., | and Gir- |
good embedding is all you need? arXiv preprint shick, R. Detectron2. https://github.com/
| arXiv:2003.11539,2020. |     |     |     |     |     |     | facebookresearch/detectron2,2019. |     |     |     |     |
| ---------------------- | --- | --- | --- | --- | --- | --- | --------------------------------- | --- | --- | --- | --- |
Touvron, H., Vedaldi, A., Douze, M., andJe´gou, H. Fix- Xie,Q.,Luong,M.-T.,Hovy,E.,andLe,Q.V. Self-training
ingthetrain-testresolutiondiscrepancy. InAdvancesin withnoisystudentimprovesimagenetclassification. In
neuralinformationprocessingsystems,pp.8252–8262, ProceedingsoftheIEEE/CVFConferenceonComputer
| 2019. |     |     |     |     |     |     | VisionandPatternRecognition,pp.10687–10698,2020. |     |     |     |     |
| ----- | --- | --- | --- | --- | --- | --- | ------------------------------------------------ | --- | --- | --- | --- |
Varadarajan,J.andOdobez,J.-M. Topicmodelsforscene Yang, Z., Lu, Y., Wang, J., Yin, X., Florencio, D., Wang,
analysisandabnormalitydetection. In2009IEEE12th L.,Zhang,C.,Zhang,L.,andLuo,J. Tap: Text-aware
InternationalConferenceonComputerVisionWorkshops, pre-trainingfortext-vqaandtext-caption. arXivpreprint
| ICCVWorkshops,pp.1338–1345.IEEE,2009. |     |     |     |     |     |     | arXiv:2012.04638,2020. |     |     |     |     |
| ------------------------------------- | --- | --- | --- | --- | --- | --- | ---------------------- | --- | --- | --- | --- |

LearningTransferableVisualModelsFromNaturalLanguageSupervision
| Yogatama, | D., d’Autume, |     | C. d. M., | Connor, | J., Kocisky, |     |
| --------- | ------------- | --- | --------- | ------- | ------------ | --- |
T.,Chrzanowski,M.,Kong,L.,Lazaridou,A.,Ling,W.,
| Yu,L.,Dyer,C.,etal.     |     |                                | Learningandevaluatinggeneral |     |     |     |
| ----------------------- | --- | ------------------------------ | ---------------------------- | --- | --- | --- |
| linguisticintelligence. |     | arXivpreprintarXiv:1901.11373, |                              |     |     |     |
2019.
| Yu, F.,   | Tang, J., Yin,  | W., | Sun,      | Y., Tian, | H., Wu,  | H.,     |
| --------- | --------------- | --- | --------- | --------- | -------- | ------- |
| and Wang, | H. Ernie-vil:   |     | Knowledge |           | enhanced | vision- |
| language  | representations |     | through   | scene     | graph.   | arXiv   |
preprintarXiv:2006.16934,2020.
| Zeiler,M.D.andFergus,R.   |     |     | Visualizingandunderstand- |     |     |     |
| ------------------------- | --- | --- | ------------------------- | --- | --- | --- |
| ingconvolutionalnetworks. |     |     | InEuropeanconferenceon    |     |     |     |
computervision,pp.818–833.Springer,2014.
| Zhai, X., | Puigcerver, | J., | Kolesnikov, |     | A., Ruyssen, | P., |
| --------- | ----------- | --- | ----------- | --- | ------------ | --- |
Riquelme,C.,Lucic,M.,Djolonga,J.,Pinto,A.S.,Neu-
| mann,M.,Dosovitskiy,A.,etal. |                                            |     |          | Alarge-scalestudyof |                 |     |
| ---------------------------- | ------------------------------------------ | --- | -------- | ------------------- | --------------- | --- |
| representation               | learning                                   |     | with the | visual              | task adaptation |     |
| benchmark.                   | arXivpreprintarXiv:1910.04867,2019.        |     |          |                     |                 |     |
| Zhang,R.                     | Makingconvolutionalnetworksshift-invariant |     |          |                     |                 |     |
again. arXivpreprintarXiv:1904.11486,2019.
Zhang,Y.,Jiang,H.,Miura,Y.,Manning,C.D.,andLan-
| glotz,C.P.                         | Contrastivelearningofmedicalvisualrepre- |     |     |     |               |     |
| ---------------------------------- | ---------------------------------------- | --- | --- | --- | ------------- | --- |
| sentationsfrompairedimagesandtext. |                                          |     |     |     | arXivpreprint |     |
arXiv:2010.00747,2020.
| Zuboff,                               | S. Big other: |     | surveillance | capitalism |                 | and the |
| ------------------------------------- | ------------- | --- | ------------ | ---------- | --------------- | ------- |
| prospectsofaninformationcivilization. |               |     |              |            | JournalofInfor- |         |
mationTechnology,30(1):75–89,2015.

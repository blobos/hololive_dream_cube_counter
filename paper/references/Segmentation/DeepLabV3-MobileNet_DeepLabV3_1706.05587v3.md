Rethinking Atrous Convolution for Semantic Image Segmentation
|     | Liang-ChiehChen | GeorgePapandreou |     | FlorianSchroff |     | HartwigAdam |     |
| --- | --------------- | ---------------- | --- | -------------- | --- | ----------- | --- |
GoogleInc.
{lcchen,gpapan,fschroff,hadam}@google.com
| 7102 ceD 5  ]VC.sc[  3v78550.6071:viXra | Abstract |     |     |      |     |             |             |
| --------------------------------------- | -------- | --- | --- | ---- | --- | ----------- | ----------- |
|                                         |          |     |     | Conv |     | Conv        | Conv        |
|                                         |          |     |     |      |     | kernel: 3x3 | kernel: 3x3 |
kernel: 3x3
|     |     |     |     | rate: 1 |     | rate: 6 | rate: 24 |
| --- | --- | --- | --- | ------- | --- | ------- | -------- |
Inthiswork,werevisitatrousconvolution,apowerfultool
rate = 24
toexplicitlyadjustfilter’sfield-of-viewaswellascontrolthe
rate = 6
rate = 1
resolutionoffeatureresponsescomputedbyDeepConvolu-
tionalNeuralNetworks,intheapplicationofsemanticimage
| segmentation. | Tohandletheproblemofsegmentingobjects |     |     |     |     |     |     |
| ------------- | ------------------------------------- | --- | --- | --- | --- | --- | --- |
atmultiplescales,wedesignmoduleswhichemployatrous
convolutionincascadeorinparalleltocapturemulti-scale Feature map Feature map Feature map
contextbyadoptingmultipleatrousrates. Furthermore,we Figure1.Atrousconvolutionwithkernelsize3×3anddifferent
proposetoaugmentourpreviouslyproposedAtrousSpatial rates. Standard convolution corresponds to atrous convolution
withrate=1.Employinglargevalueofatrousrateenlargesthe
PyramidPoolingmodule,whichprobesconvolutionalfea-
model’sfield-of-view,enablingobjectencodingatmultiplescales.
turesatmultiplescales,withimage-levelfeaturesencoding
| globalcontextandfurtherboostperformance. |     |     | Wealsoelab- |     |     |     |     |
| ---------------------------------------- | --- | --- | ----------- | --- | --- | --- | --- |
orateonimplementationdetailsandshareourexperience
responsesarecomputedwithinDCNNswithoutrequiring
| ontrainingoursystem. | Theproposed‘DeepLabv3’system |     |     |     |     |     |     |
| -------------------- | ---------------------------- | --- | --- | --- | --- | --- | --- |
learningextraparameters.
significantlyimprovesoverourpreviousDeepLabversions
Anotherdifficultycomesfromtheexistenceofobjects
withoutDenseCRFpost-processingandattainscomparable
|     |     |     |     | atmultiplescales. | Severalmethodshavebeenproposedto |     |     |
| --- | --- | --- | --- | ----------------- | -------------------------------- | --- | --- |
performancewithotherstate-of-artmodelsonthePASCAL
handletheproblemandwemainlyconsiderfourcategories
VOC2012semanticimagesegmentationbenchmark.
|     |     |     |     | in this work, | as illustrated | in Fig. 2. First,  | the DCNN is       |
| --- | --- | --- | --- | ------------- | -------------- | ------------------ | ----------------- |
|     |     |     |     | applied to    | an image       | pyramid to extract | features for each |
scaleinput[22,19,69,55,12,11]whereobjectsatdifferent
1.Introduction
|     |     |     |     | scales become | prominent | at different feature | maps. Sec- |
| --- | --- | --- | --- | ------------- | --------- | -------------------- | ---------- |
Forthetaskofsemanticsegmentation[20,63,14,97,7], ond,theencoder-decoderstructure[3,71,25,54,70,68,39]
weconsidertwochallengesinapplyingDeepConvolutional exploitsmulti-scalefeaturesfromtheencoderpartandre-
NeuralNetworks(DCNNs)[50]. Thefirstoneisthereduced coversthespatialresolutionfromthedecoderpart. Third,
featureresolutioncausedbyconsecutivepoolingoperations extramodulesarecascadedontopoftheoriginalnetworkfor
|                |                 |              |              | capturinglongrangeinformation. |     | Inparticular,DenseCRF |     |
| -------------- | --------------- | ------------ | ------------ | ------------------------------ | --- | --------------------- | --- |
| or convolution | striding, which | allows DCNNs | to learn in- |                                |     |                       |     |
creasingly abstract feature representations. However, this [45]isemployedtoencodepixel-levelpairwisesimilarities
invariancetolocalimagetransformationmayimpededense [10,96,55,73],while[59,90]developseveralextraconvo-
prediction tasks, where detailed spatial information is de- lutional layers in cascade to gradually capture long range
sired. To overcome this problem, we advocate the use of context. Fourth, spatial pyramid pooling [11, 95] probes
anincomingfeaturemapwithfiltersorpoolingoperations
atrousconvolution[36,26,74,66],whichhasbeenshown
tobeeffectiveforsemanticimagesegmentation[10,90,11]. atmultipleratesandmultipleeffectivefield-of-views,thus
Atrousconvolution,alsoknownasdilatedconvolution,al- capturingobjectsatmultiplescales.
lows us to repurpose ImageNet [72] pretrained networks In this work, we revisit applying atrous convolution,
toextractdenserfeaturemapsbyremovingthedownsam- whichallowsustoeffectivelyenlargethefieldofviewof
pling operations from the last few layers and upsampling filterstoincorporatemulti-scalecontext,intheframeworkof
thecorrespondingfilterkernels,equivalenttoinsertingholes bothcascadedmodulesandspatialpyramidpooling. Inpar-
(‘trous’inFrench)betweenfilterweights.Withatrousconvo- ticular,ourproposedmoduleconsistsofatrousconvolution
lution,oneisabletocontroltheresolutionatwhichfeature withvariousratesandbatchnormalizationlayerswhichwe
1

Small Resolution
2x up
Merge
Spatial Pyramid Pooling
2x up
Atrous
Convolution
2x up
| Image Scale 1 | Image Scale 2 |     | Image |     |     | Image |     | Image |     |     | Image |
| ------------- | ------------- | --- | ----- | --- | --- | ----- | --- | ----- | --- | --- | ----- |
(a)ImagePyramid (b)Encoder-Decoder (c)Deeperw.AtrousConvolution (d)SpatialPyramidPooling
Figure2.Alternativearchitecturestocapturemulti-scalecontext.
foundimportanttobetrainedaswell. Weexperimentwith the encoder where the spatial dimension of feature maps
layingoutthemodulesincascadeorinparallel(specifically, isgradually reducedand thuslonger rangeinformation is
AtrousSpatialPyramidPooling(ASPP)method[11]). We moreeasilycapturedinthedeeperencoderoutput,and(b)
discussanimportantpracticalissuewhenapplyinga3×3 thedecoderwhereobjectdetailsandspatialdimensionare
atrousconvolutionwithanextremelylargerate,whichfails graduallyrecovered. Forexample,[60,64]employdeconvo-
to capture long range information due to image boundary lution[92]tolearntheupsamplingoflowresolutionfeature
effects, effectively simply degenerating to 1×1 convolu- responses. SegNet[3]reusesthepoolingindicesfromthe
tion, and propose to incorporate image-level features into encoderandlearnextraconvolutionallayerstodensifythe
the ASPP module. Furthermore, we elaborate on imple- featureresponses,whileU-Net[71]addsskipconnections
mentationdetailsandshareexperienceontrainingthepro- fromtheencoderfeaturestothecorrespondingdecoderacti-
posedmodels,includingasimpleyeteffectivebootstrapping vations,and[25]employsaLaplacianpyramidreconstruc-
methodforhandlingrareandfinelyannotatedobjects. Inthe tionnetwork. Morerecently,RefineNet[54]and[70,68,39]
end,ourproposedmodel,‘DeepLabv3’improvesoverour have demonstrated the effectiveness of models based on
previousworks[10,11]andattainsperformanceof85.7% encoder-decoderstructureonseveralsemanticsegmentation
onthePASCALVOC2012testsetwithoutDenseCRFpost- benchmarks. This type of model is also explored in the
| processing. |     |     |     |     |     | contextofobjectdetection[56,77]. |         |            |          |       |         |
| ----------- | --- | --- | --- | --- | --- | -------------------------------- | ------- | ---------- | -------- | ----- | ------- |
|             |     |     |     |     |     | Context                          | module: | This model | contains | extra | modules |
2.RelatedWork
|     |     |     |     |     |     | laid out | in cascade | to encode | long-range | context. | One ef- |
| --- | --- | --- | --- | --- | --- | -------- | ---------- | --------- | ---------- | -------- | ------- |
fectivemethodistoincorporateDenseCRF[45](witheffi-
Ithasbeenshownthatglobalfeaturesorcontextualin-
cienthigh-dimensionalfilteringalgorithms[2])toDCNNs
| teractions         | [33, 76, 43, | 48, 27, | 89] are beneficial     |     | in cor- |          |                                             |     |     |     |     |
| ------------------ | ------------ | ------- | ---------------------- | --- | ------- | -------- | ------------------------------------------- | --- | --- | --- | --- |
|                    |              |         |                        |     |         | [10,11]. | Furthermore,[96,55,73]proposetojointlytrain |     |     |     |     |
| rectly classifying | pixels       | for     | semantic segmentation. |     | In      |          |                                             |     |     |     |     |
this work, we discuss four types of Fully Convolutional boththeCRFandDCNNcomponents,while[59,90]em-
ployseveralextraconvolutionallayersontopofthebelief
| Networks | (FCNs) [74, | 60] (see | Fig. 2 | for illustration) |     |     |     |     |     |     |     |
| -------- | ----------- | -------- | ------ | ----------------- | --- | --- | --- | --- | --- | --- | --- |
mapsofDCNNs(beliefmapsarethefinalDCNNfeature
thatexploitcontextinformationforsemanticsegmentation
mapsthatcontainoutputchannelsequaltothenumberof
[30,15,62,9,96,55,65,73,87].
|               |                                  |     |     |     |     | predictedclasses)tocapturecontextinformation. |     |     |     |     | Recently, |
| ------------- | -------------------------------- | --- | --- | --- | --- | --------------------------------------------- | --- | --- | --- | --- | --------- |
| Imagepyramid: | Thesamemodel,typicallywithshared |     |     |     |     |                                               |     |     |     |     |           |
weights,isappliedtomulti-scaleinputs. Featureresponses [41]proposestolearnageneralandsparsehigh-dimensional
|     |     |     |     |     |     | convolution | (bilateral | convolution), |     | and [82, | 8] combine |
| --- | --- | --- | --- | --- | --- | ----------- | ---------- | ------------- | --- | -------- | ---------- |
fromthesmallscaleinputsencodethelong-rangecontext,
|     |     |     |     |     |     | Gaussian | Conditional | Random | Fields | and DCNNs | for se- |
| --- | --- | --- | --- | --- | --- | -------- | ----------- | ------ | ------ | --------- | ------- |
whilethelargescaleinputspreservethesmallobjectdetails.
manticsegmentation.
TypicalexamplesincludeFarabetetal.[22]whotransform
the input image through a Laplacian pyramid, feed each Spatialpyramidpooling: Thismodelemploysspatial
| scale input | to a DCNN | and merge | the feature | maps | from |     |     |     |     |     |     |
| ----------- | --------- | --------- | ----------- | ---- | ---- | --- | --- | --- | --- | --- | --- |
pyramidpooling[28,49]tocapturecontextatseveralranges.
allthescales. [19,69]applymulti-scaleinputssequentially Theimage-levelfeaturesareexploitedinParseNet[58]for
from coarse-to-fine, while [55, 12, 11] directly resize the globalcontextinformation. DeepLabv2[11]proposesatrous
input for several scales and fuse the features from all the spatialpyramidpooling(ASPP),whereparallelatrouscon-
scales. Themaindrawbackofthistypeofmodelsisthatit volutionlayerswithdifferentratescapturemulti-scaleinfor-
doesnotscalewellforlarger/deeperDCNNs(e.g.,networks mation. Recently, Pyramid Scene Parsing Net (PSP) [95]
like[32,91,86])duetolimitedGPUmemoryandthusitis performsspatialpoolingatseveralgridscalesanddemon-
usuallyappliedduringtheinferencestage[16]. stratesoutstandingperformanceonseveralsemanticsegmen-
Encoder-decoder: Thismodelconsistsoftwoparts: (a) tationbenchmarks.ThereareothermethodsbasedonLSTM

| [35]toaggregateglobalcontext[53,6,88]. |     |     |     | Spatialpyramid |     |     |     |     |     |     |     |     |
| -------------------------------------- | --- | --- | --- | -------------- | --- | --- | --- | --- | --- | --- | --- | --- |
poolinghasalsobeenappliedinobjectdetection[31].
(cid:88)
|                           |                 |                        |        |             |          |     | y[i]= |     | x[i+r·k]w[k] |     |     | (1) |
| ------------------------- | --------------- | ---------------------- | ------ | ----------- | -------- | --- | ----- | --- | ------------ | --- | --- | --- |
| In this                   | work, we        | mainly explore         | atrous | convolution |          |     |       |     |              |     |     |     |
| [36, 26,                  | 74, 66, 10, 90, | 11] as a context       | module |             | and tool |     |       | k   |              |     |     |     |
| forspatialpyramidpooling. |                 | Ourproposedframeworkis |        |             |          |     |       |     |              |     |     |     |
wheretheatrousratercorrespondstothestridewithwhich
generalinthesensethatitcouldbeappliedtoanynetwork.
Tobeconcrete,weduplicateseveralcopiesoftheoriginal wesampletheinputsignal,whichisequivalenttoconvolving
|     |     |     |     |     |     | the input | x with upsampled |     | filters | produced | by inserting |     |
| --- | --- | --- | --- | --- | --- | --------- | ---------------- | --- | ------- | -------- | ------------ | --- |
lastblockinResNet[32]andarrangethemincascade,and
alsorevisittheASPPmodule[11]whichcontainsseveral r−1zerosbetweentwoconsecutivefiltervaluesalongeach
atrousconvolutionsinparallel. Notethatourcascadedmod- spatialdimension(hencethenameatrousconvolutionwhere
|     |     |     |     |     |     | the French | word trous | means | holes | in English). | Standard |     |
| --- | --- | --- | --- | --- | --- | ---------- | ---------- | ----- | ----- | ------------ | -------- | --- |
ulesareapplieddirectlyonthefeaturemapsinsteadofbelief
maps. Fortheproposedmodules,weexperimentallyfindit convolution is a special case for rate r = 1, and atrous
convolutionallowsustoadaptivelymodifyfilter’sfield-of-
| importanttotrainwithbatchnormalization[38]. |     |     |     | Tofurther |     |     |     |     |     |     |     |     |
| ------------------------------------------- | --- | --- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
captureglobalcontext,weproposetoaugmentASPPwith viewbychangingtheratevalue. SeeFig.1forillustration.
image-levelfeatures,similarto[58,95].
|     |     |     |     |     |     | Atrous | convolution | also | allows | us to explicitly |     | control |
| --- | --- | --- | --- | --- | --- | ------ | ----------- | ---- | ------ | ---------------- | --- | ------- |
Atrous convolution: Models based on atrous convolu- howdenselytocomputefeatureresponsesinfullyconvolu-
tionhavebeenactivelyexploredforsemanticsegmentation. tionalnetworks. Here,wedenotebyoutput stridetheratio
| For example, | [85] experiments | with | the effect | of  | modify- |     |     |     |     |     |     |     |
| ------------ | ---------------- | ---- | ---------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
ofinputimagespatialresolutiontofinaloutputresolution.
ingatrousratesforcapturinglong-rangeinformation,[84] FortheDCNNs[47,78,32]deployedforthetaskofimage
| adopts | hybrid atrous | rates within | the last | two blocks | of  |     |     |     |     |     |     |     |
| ------ | ------------- | ------------ | -------- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
classification,thefinalfeatureresponses(beforefullycon-
ResNet,while[18]furtherproposestolearnthedeformable nectedlayersorglobalpooling)is32timessmallerthanthe
convolutionwhichsamplestheinputfeatureswithlearned inputimagedimension,andthusoutput stride=32. Ifone
| offset,generalizingatrousconvolution. |     |     | Tofurtherimprove |     |     |            |           |     |                 |     |          |      |
| ------------------------------------- | --- | --- | ---------------- | --- | --- | ---------- | --------- | --- | --------------- | --- | -------- | ---- |
|                                       |     |     |                  |     |     | would like | to double | the | spatial density | of  | computed | fea- |
thesegmentationmodelaccuracy,[83]exploitsimagecap- tureresponsesintheDCNNs(i.e.,output stride=16),the
tions,[40]utilizesvideomotion,and[44]incorporatesdepth strideoflastpoolingorconvolutionallayerthatdecreases
information. Besides,atrousconvolutionhasbeenapplied resolutionissetto1toavoidsignaldecimation. Then,all
toobjectdetectionby[66,17,37]. subsequent convolutional layers are replaced with atrous
|     |     |     |     |     |     | convolutionallayershavingrater |     |     |     | = 2. Thisallowsusto |     |     |
| --- | --- | --- | --- | --- | --- | ------------------------------ | --- | --- | --- | ------------------- | --- | --- |
3.Methods
extractdenserfeatureresponseswithoutrequiringlearning
|     |     |     |     |     |     | anyextraparameters. |     | Pleasereferto[11]formoredetails. |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ------------------- | --- | -------------------------------- | --- | --- | --- | --- |
Inthissection,wereviewhowatrousconvolutionisap-
| plied to | extract dense | features for | semantic | segmentation. |     |     |     |     |     |     |     |     |
| -------- | ------------- | ------------ | -------- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- |
Wethendiscusstheproposedmoduleswithatrousconvolu- 3.2.GoingDeeperwithAtrousConvolution
tionmodulesemployedincascadeorinparallel.
Wefirstexploredesigningmoduleswithatrousconvolu-
3.1.AtrousConvolutionforDenseFeatureExtrac-
|      |     |     |     |     |     | tionlaidoutincascade.                              |     | Tobeconcrete,weduplicateseveral |     |     |     |     |
| ---- | --- | --- | --- | --- | --- | -------------------------------------------------- | --- | ------------------------------- | --- | --- | --- | --- |
| tion |     |     |     |     |     | copiesofthelastResNetblock,denotedasblock4inFig.3, |     |                                 |     |     |     |     |
DeepConvolutionalNeuralNetworks(DCNNs)[50]de- andarrangethemincascade. Therearethree3×3convolu-
tionsinthoseblocks,andthelastconvolutioncontainsstride
ployedinfullyconvolutionalfashion[74,60]haveshownto
beeffectiveforthetaskofsemanticsegmentation. However, 2 except the one in last block, similar to original ResNet.
Themotivationbehindthismodelisthattheintroducedstrid-
| the repeated | combination | of max-pooling |     | and striding | at  |     |     |     |     |     |     |     |
| ------------ | ----------- | -------------- | --- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- |
ingmakesiteasytocapturelongrangeinformationinthe
consecutivelayersofthesenetworkssignificantlyreduces
thespatialresolutionoftheresultingfeaturemaps,typically deeperblocks. Forexample,thewholeimagefeaturecould
besummarizedinthelastsmallresolutionfeaturemap,as
| by a factor | of 32 across                               | each direction | in  | recent | DCNNs |                        |     |                               |     |     |     |     |
| ----------- | ------------------------------------------ | -------------- | --- | ------ | ----- | ---------------------- | --- | ----------------------------- | --- | --- | --- | --- |
|             |                                            |                |     |        |       | illustratedinFig.3(a). |     | However,wediscoverthatthecon- |     |     |     |     |
| [47,78,32]. | Deconvolutionallayers(ortransposedconvolu- |                |     |        |       |                        |     |                               |     |     |     |     |
secutivestridingisharmfulforsemanticsegmentation(see
tion)[92,60,64,3,71,68]havebeenemployedtorecover
Tab.1inSec.4)sincedetailinformationisdecimated,and
thespatialresolution.Instead,weadvocatetheuseof‘atrous
convolution’,originallydevelopedfortheefficientcomputa- thusweapplyatrousconvolutionwithratesdeterminedby
|     |     |     |     |     |     | thedesiredoutput | stridevalue,asshowninFig.3(b)where |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ---------------- | ---------------------------------- | --- | --- | --- | --- | --- |
tionoftheundecimatedwavelettransforminthe“algorithme
|     |     |     |     |     |     | output stride=16. |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ----------------- | --- | --- | --- | --- | --- | --- |
a`trous”schemeof[36]andusedbeforeintheDCNNcontext
by[26,74,66]. In this proposed model, we experiment with cascaded
Considertwo-dimensionalsignals,foreachlocationion ResNet blocks up to block7 (i.e., extra block5, block6,
the output y and a filter w, atrous convolution is applied block7asreplicasofblock4),whichhasoutput stride=256
| overtheinputfeaturemapx: |     |     |     |     |     | ifnoatrousconvolutionisapplied. |     |     |     |     |     |     |
| ------------------------ | --- | --- | --- | --- | --- | ------------------------------- | --- | --- | --- | --- | --- | --- |

Conv1
+
Pool1 Block1 Block2 Block3 Block4 Block5 Block6 Block7
output
Image stride 4 8 16 32 64 128 256 256
(a)Goingdeeperwithoutatrousconvolution.
Conv1 rate=2 rate=4 rate=8 rate=16
+
Pool1 Block1 Block2 Block3 Block4 Block5 Block6 Block7
output
Image stride 4 8 16 16 16 16 16 16
(b)Goingdeeperwithatrousconvolution.Atrousconvolutionwithrate>1isappliedafterblock3whenoutput stride=16.
Figure3.Cascadedmoduleswithoutandwithatrousconvolution.
3.2.1 Multi-gridMethod 1
Motivated by multi-grid methods which employ a hierar- 0.8
chyofgridsofdifferentsizes[4,81,5,67]andfollowing
[84, 18], we adopt different atrous rates within block4 to 0.6
block7intheproposedmodel. Inparticular, wedefineas
0.4
Multi Grid=(r ,r ,r )theunitratesforthethreeconvo-
1 2 3
lutionallayerswithinblock4toblock7. Thefinalatrousrate
0.2
fortheconvolutionallayerisequaltothemultiplicationof
theunitrateandthecorrespondingrate. Forexample,when 0
0 20 40 60 80
output stride = 16 and Multi Grid = (1,2,4), the three
convolutions will have rates = 2·(1,2,4) = (2,4,8) in
theblock4,respectively.
3.3.AtrousSpatialPyramidPooling
WerevisittheAtrousSpatialPyramidPoolingproposed
in[11],wherefourparallelatrousconvolutionswithdifferent
atrousratesareappliedontopofthefeaturemap. ASPPis
inspiredbythesuccessofspatialpyramidpooling[28,49,
31] which showed that it is effective to resample features
atdifferentscalesforaccuratelyandefficientlyclassifying
regionsofanarbitraryscale. Differentfrom[11],weinclude
batchnormalizationwithinASPP.
ASPP with different atrous rates effectively captures
multi-scaleinformation. However,wediscoverthatasthe
sampling rate becomes larger, the number of valid filter
weights (i.e., the weights that are applied to the valid fea-
tureregion,insteadofpaddedzeros)becomessmaller. This
effect is illustrated in Fig. 4 when applying a 3×3 filter
toa65×65featuremapwithdifferentatrousrates. Inthe
extremecasewheretheratevalueisclosetothefeaturemap
size,the3×3filter,insteadofcapturingthewholeimage
context,degeneratestoasimple1×1filtersinceonlythe
centerfilterweightiseffective.
Toovercomethisproblemandincorporateglobalcontext
information to the model, we adopt image-level features,
similar to [58, 95]. Specifically, we apply global average
tnuoc
dezilamroN
1 valid weight
4 valid weights
9 valid weights
atrous rate
Figure4.Normalizedcountsofvalidweightswitha3×3filter
ona65×65featuremapasatrousratevaries. Whenatrousrate
issmall, allthe9filterweightsareappliedtomostofthevalid
regiononfeaturemap,whileatrousrategetslarger,the3×3filter
degeneratestoa1×1filtersinceonlythecenterweightiseffective.
pooling on the last feature map of the model, feed the re-
sultingimage-levelfeaturestoa1×1convolutionwith256
filters (and batch normalization [38]), and then bilinearly
upsamplethefeaturetothedesiredspatialdimension. Inthe
end,ourimprovedASPPconsistsof(a)one1×1convolution
andthree3×3convolutionswithrates=(6,12,18)when
output stride=16(allwith256filtersandbatchnormaliza-
tion),and(b)theimage-levelfeatures,asshowninFig.5.
Notethattheratesaredoubledwhenoutput stride=8. The
resulting features from all the branches are then concate-
natedandpassthroughanother1×1convolution(alsowith
256filtersandbatchnormalization)beforethefinal1×1
convolutionwhichgeneratesthefinallogits.
4.ExperimentalEvaluation
WeadapttheImageNet-pretrained[72]ResNet[32]to
thesemanticsegmentationbyapplyingatrousconvolution
toextractdensefeatures. Recallthatoutput strideisdefined
as the ratio of input image spatial resolution to final out-

(a) Atrous Spatial
Pyramid Pooling
1x1 Conv
|     | Conv1 |     |        |        |     |        | rate=2 |        |     | 3x3 Conv | Concat   |     |     |
| --- | ----- | --- | ------ | ------ | --- | ------ | ------ | ------ | --- | -------- | -------- | --- | --- |
|     | +     |     |        |        |     |        |        |        |     | rate=6   | +        |     |     |
|     | Pool1 |     | Block1 | Block2 |     | Block3 |        | Block4 |     | 3x3 Conv | 1x1 Conv |     |     |
rate=12
3x3 Conv
o u t p u t
| Image |     | 4   |     | 8   |     | 16  |     | 16  |     | rate=18 |     | 16  |     |
| ----- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- |
s tr i d e
(b) Image Pooling
Figure5.Parallelmoduleswithatrousconvolution(ASPP),augmentedwithimage-levelfeatures.
put resolution. For example, when output stride = 8, the output stride 8 16 32 64 128 256
lasttwoblocks(block3andblock4inournotation)inthe
|     |     |     |     |     |     |     |     | mIOU |     | 75.18 73.88 | 70.06 | 59.99 42.34 | 20.29 |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | ----------- | ----- | ----------- | ----- |
originalResNetcontainsatrousconvolutionwithrate=2
Table1.Goingdeeperwithatrousconvolutionwhenemploying
| andrate=4respectively. |     |     | Ourimplementationisbuilton |     |     |     |     |           |      |                      |        |         |          |
| ---------------------- | --- | --- | -------------------------- | --- | --- | --- | --- | --------- | ---- | -------------------- | ------ | ------- | -------- |
|                        |     |     |                            |     |     |     |     | ResNet-50 | with | block7 and different | output | stride. | Adopting |
TensorFlow[1].
|                                           |              |     |           |      |       |      |     | output stride=8leadstobetterperformanceatthecostofmore |     |     |     |     |     |
| ----------------------------------------- | ------------ | --- | --------- | ---- | ----- | ---- | --- | ------------------------------------------------------ | --- | --- | --- | --- | --- |
| WeevaluatetheproposedmodelsonthePASCALVOC |              |     |           |      |       |      |     | memoryusage.                                           |     |     |     |     |     |
| 2012 semantic                             | segmentation |     | benchmark | [20] | which | con- |     |                                                        |     |     |     |     |     |
tains20foregroundobjectclassesandonebackgroundclass.
|     |     |     |     |     |     |     |     | convolutionallowsustocontroloutput |     |     |     | stridevalueatdif- |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------------------------------- | --- | --- | --- | ----------------- | --- |
Theoriginaldatasetcontains1,464(train),1,449(val),and
1,456(test)pixel-levellabeledimagesfortraining,valida- ferenttrainingstageswithoutrequiringlearningextramodel
|                               |     |     |                         |     |     |     |     | parameters.                    | Alsonotethattrainingwithoutput |     |                        |     | stride=16 |
| ----------------------------- | --- | --- | ----------------------- | --- | --- | --- | --- | ------------------------------ | ------------------------------ | --- | ---------------------- | --- | --------- |
| tion,andtesting,respectively. |     |     | Thedatasetisaugmentedby |     |     |     |     |                                |                                |     |                        |     |           |
|                               |     |     |                         |     |     |     |     | isseveraltimesfasterthanoutput |                                |     | stride=8sincetheinter- |     |           |
theextraannotationsprovidedby[29],resultingin10,582
(trainaug)trainingimages. Theperformanceismeasuredin mediatefeaturemapsarespatiallyfourtimessmaller, but
|     |     |     |     |     |     |     |     | atasacrificeofaccuracysinceoutput |     |     |     | stride=16provides |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --------------------------------- | --- | --- | --- | ----------------- | --- |
termsofpixelintersection-over-union(IOU)averagedacross
| the21classes. |     |     |     |     |     |     |     | coarserfeaturemaps. |     |                               |     |     |     |
| ------------- | --- | --- | --- | --- | --- | --- | --- | ------------------- | --- | ----------------------------- | --- | --- | --- |
|               |     |     |     |     |     |     |     | Upsamplinglogits:   |     | Inourpreviousworks[10,11],the |     |     |     |
4.1.TrainingProtocol targetgroundtruthsaredownsampledby8duringtraining
|     |     |     |     |     |     |     |     | when output | stride | = 8. We | find it | important | to keep the |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------- | ------ | ------- | ------- | --------- | ----------- |
Inthissubsection,wediscussdetailsofourtrainingpro-
|     |     |     |     |     |     |     |     | groundtruths | intact | and instead | upsample | the | final logits, |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------ | ------ | ----------- | -------- | --- | ------------- |
tocol.
Learningratepolicy: Similarto[58,11],weemploya sincedownsamplingthegroundtruthsremovesthefineanno-
tationsresultinginnoback-propagationofdetails.
“poly”learningratepolicywheretheinitiallearningrateis
|                 |     |      |        |           |       |     |     | Data | augmentation: | We  | apply data | augmentation | by  |
| --------------- | --- | ---- | ------ | --------- | ----- | --- | --- | ---- | ------------- | --- | ---------- | ------------ | --- |
| multipliedby(1− |     | iter | )power | withpower | =0.9. |     |     |      |               |     |            |              |     |
maxiter
|           |                                          |     |     |     |     |     |     | randomly | scaling | the input | images | (from 0.5 | to 2.0) and |
| --------- | ---------------------------------------- | --- | --- | --- | --- | --- | --- | -------- | ------- | --------- | ------ | --------- | ----------- |
| Cropsize: | Followingtheoriginaltrainingprotocol[10, |     |     |     |     |     |     |          |         |           |        |           |             |
randomlyleft-rightflippingduringtraining.
| 11], patches | are | cropped | from the | image | during | training. |     |     |     |     |     |     |     |
| ------------ | --- | ------- | -------- | ----- | ------ | --------- | --- | --- | --- | --- | --- | --- | --- |
Foratrousconvolutionwithlargeratestobeeffective,large
4.2.GoingDeeperwithAtrousConvolution
cropsizeisrequired;otherwise,thefilterweightswithlarge
atrousratearemostlyappliedtothepaddedzeroregion. We Wefirstexperimentwithbuildingmoreblockswithatrous
convolutionincascade.
thusemploycropsizetobe513duringbothtrainingandtest
onPASCALVOC2012dataset. ResNet-50: InTab.1,weexperimentwiththeeffectof
Batch normalization: Our added modules on top of output stridewhenemployingResNet-50withblock7(i.e.,
ResNet all include batch normalization parameters [38], extrablock5,block6,andblock7). Asshowninthetable,in
whichwefoundimportanttobetrainedaswell. Sincelarge thecaseofoutput stride=256(i.e.,noatrousconvolution
atall),theperformanceismuchworsethantheothersdue
batchsizeisrequiredtotrainbatchnormalizationparame-
ters,weemployoutput stride=16andcomputethebatch to the severe signal decimation. When output stride gets
normalizationstatisticswithabatchsizeof16. Thebatch larger and apply atrous convolution correspondingly, the
normalizationparametersaretrainedwithdecay=0.9997. performanceimprovesfrom20.29%to75.18%,showingthat
Aftertrainingonthetrainaugsetwith30Kiterationsandini- atrousconvolutionisessentialwhenbuildingmoreblocks
tiallearningrate=0.007,wethenfreezebatchnormalization cascadedlyforsemanticsegmentation.
parameters,employoutput stride=8,andtrainontheoffi- ResNet-50vs. ResNet-101: WereplaceResNet-50with
cialPASCALVOC2012trainvalsetforanother30Kitera- deepernetworkResNet-101andchangethenumberofcas-
tionsandsmallerbaselearningrate=0.001. Notethatatrous cadedblocks.AsshowninTab.2,theperformanceimproves

Network block4 block5 block6 block7 Method OS=16 OS=8 MS Flip mIOU
ResNet-50 64.81 72.14 74.29 73.88 block7+ (cid:88) 76.66
ResNet-101 68.39 73.21 75.34 75.76 MG(1,2,1) (cid:88) 78.05
(cid:88) (cid:88) 78.93
Table 2. Going deeper with atrous convolution when employ-
(cid:88) (cid:88) (cid:88) 79.35
ing ResNet-50 and ResNet-101 with different number of cas-
cadedblocksatoutput stride=16.Networkstructures‘block4’, Table4.Inferencestrategyonthevalset. MG:Multi-grid. OS:
‘block5’, ‘block6’, and ‘block7’ add extra 0, 1, 2, 3 cascaded output stride. MS:Multi-scaleinputsduringtest. Flip: Adding
modulesrespectively.Theperformanceisgenerallyimprovedby left-rightflippedinputs.
adoptingmorecascadedblocks.
Multi-Grid ASPP Image
(1,1,1) (1,2,1) (1,2,4) (6,12,18) (6,12,18,24) Pooling mIOU
Multi-Grid block4 block5 block6 block7
(cid:88) (cid:88) 75.36
(cid:88) (cid:88) 75.93
(1,1,1) 68.39 73.21 75.34 75.76
(cid:88) (cid:88) 76.58
(1,2,1) 70.23 75.67 76.09 76.66 (cid:88) (cid:88) 76.46
(1,2,3) 73.14 75.78 75.96 76.11 (cid:88) (cid:88) (cid:88) 77.21
Table5.AtrousSpatialPyramidPoolingwithmulti-gridmethod
(1,2,4) 73.45 75.74 75.85 76.02
andimage-levelfeaturesatoutput stride=16.
(2,2,2) 71.45 74.30 74.70 74.62
Table3.Employingmulti-gridmethodforResNet-101withdif-
Method OS=16 OS=8 MS Flip COCO mIOU
ferentnumberofcascadedblocksatoutput stride=16.Thebest
modelperformanceisshowninbold. MG(1,2,4)+ (cid:88) 77.21
ASPP(6,12,18)+ (cid:88) 78.51
ImagePooling (cid:88) (cid:88) 79.45
(cid:88) (cid:88) (cid:88) 79.77
asmoreblocksareadded,butthemarginofimprovement (cid:88) (cid:88) (cid:88) (cid:88) 82.70
becomessmaller. Noticeably,employingblock7toResNet- Table6.Inferencestrategyonthevalset:MG:Multi-grid.ASPP:
50decreasesslightlytheperformancewhileitstillimproves Atrousspatialpyramidpooling. OS:output stride. MS:Multi-
theperformanceforResNet-101. scale inputs during test. Flip: Adding left-right flipped inputs.
Multi-grid: Weapplythemulti-gridmethodtoResNet- COCO:ModelpretrainedonMS-COCO.
101withseveralcascadedlyaddedblocksinTab.3. Theunit
rates,Multi Grid = (r ,r ,r ),areappliedtoblock4and
1 2 3 ASPP: In Tab. 5, we experiment with the effect of in-
alltheotheraddedblocks.Asshowninthetable,weobserve
corporating multi-grid in block4 and image-level features
that(a)applyingmulti-gridmethodisgenerallybetterthan
to the improved ASPP module. We first fix ASPP =
thevanillaversionwhere(r ,r ,r )=(1,1,1),(b)simply
1 2 3 (6,12,18) (i.e., employ rates = (6,12,18) for the three
doublingtheunitrates(i.e., (r ,r ,r ) = (2,2,2))isnot
1 2 3 parallel 3×3 convolution branches), and vary the multi-
effective,and(c)goingdeeperwithmulti-gridimprovesthe
grid value. Employing Multi Grid = (1,2,1) is better
performance. Ourbestmodelisthecasewhereblock7and
than Multi Grid = (1,1,1), while further improvement
(r ,r ,r )=(1,2,1)areemployed.
1 2 3 is attained by adopting Multi Grid = (1,2,4) in the con-
Inference strategy on val set: The proposed model is
text of ASPP = (6,12,18) (cf., the ‘block4’ column in
trainedwithoutput stride=16,andthenduringinference
Tab.3). Ifweadditionallyemployanotherparallelbranch
we apply output stride = 8 to get more detailed feature
withrate = 24forlongerrangecontext,theperformance
map. As shown in Tab. 4, interestingly, when evaluating
dropsslightlyby0.12%. Ontheotherhand,augmentingthe
our best cascaded model with output stride = 8, the per-
ASPPmodulewithimage-levelfeatureiseffective,reaching
formanceimprovesoverevaluatingwithoutput stride=16
thefinalperformanceof77.21%.
by 1.39%. The performance is further improved by per-
Inference strategy on val set: Similarly, we apply
forming inference on multi-scale inputs (with scales =
output stride=8duringinferenceoncethemodelistrained.
{0.5,0.75,1.0,1.25,1.5,1.75}) and also left-right flipped
As shown in Tab. 6, employing output stride = 8 brings
images. In particular, we compute as the final result the
1.3%improvementoverusingoutput stride=16,adopting
averageprobabilitiesfromeachscaleandflippedimages.
multi-scaleinputsandaddingleft-rightflippedimagesfur-
therimprovetheperformanceby0.94%and0.32%,respec-
4.3.AtrousSpatialPyramidPooling
tively. ThebestmodelwithASPPattainstheperformance
We then experiment with the Atrous Spatial Pyramid of79.77%,betterthanthebestmodelwithcascadedatrous
Pooling(ASPP)modulewiththemaindifferencesfrom[11] convolutionmodules(79.35%),andthusisselectedasour
beingthatbatchnormalizationparameters[38]arefine-tuned finalmodelfortestsetevaluation.
andimage-levelfeaturesareincluded. ComparisonwithDeepLabv2: Bothourbestcascaded

model (in Tab. 4) and ASPP model (in Tab. 6) (in both Method mIOU
| cases without | DenseCRF | post-processing |     |     | or  | MS-COCO |          |          |     |         |      |
| ------------- | -------- | --------------- | --- | --- | --- | ------- | -------- | -------- | --- | ------- | ---- |
|               |          |                 |     |     |     |         | Adelaide | VeryDeep | FCN | VOC[85] | 79.1 |
pre-training)alreadyoutperformDeepLabv2(77.69%with
|                                      |     |     |     |     |     |          | LRR 4x | ResNet-CRF[25] |     |     | 79.3 |
| ------------------------------------ | --- | --- | --- | --- | --- | -------- | ------ | -------------- | --- | --- | ---- |
| DenseCRFandpretrainedonMS-COCOinTab. |     |     |     |     |     | 4of[11]) |        |                |     |     |      |
onthePASCALVOC2012valset.Theimprovementmainly DeepLabv2-CRF[11] 79.7
|     |     |     |     |     |     |     | CentraleSupelecDeepG-CRF[8] |     |     |     | 80.2 |
| --- | --- | --- | --- | --- | --- | --- | --------------------------- | --- | --- | --- | ---- |
comesfromincludingandfine-tuningbatchnormalization
|     |     |     |     |     |     |     | HikSeg | COCO[80] |     |     | 81.4 |
| --- | --- | --- | --- | --- | --- | --- | ------ | -------- | --- | --- | ---- |
parameters[38]intheproposedmodelsandhavingabetter
|     |     |     |     |     |     |     | SegModel[75] |     |     |     | 81.8 |
| --- | --- | --- | --- | --- | --- | --- | ------------ | --- | --- | --- | ---- |
waytoencodemulti-scalecontext.
|           |                                      |     |     |     |     |     | DeepLayerCascade(LC)[52] |     |     |     | 82.7 |
| --------- | ------------------------------------ | --- | --- | --- | --- | --- | ------------------------ | --- | --- | --- | ---- |
| Appendix: | Weshowmoreexperimentalresults,suchas |     |     |     |     |     |                          |     |     |     |      |
|           |                                      |     |     |     |     |     | TuSimple[84]             |     |     |     | 83.1 |
theeffectofhyperparametersandCityscapes[14]results,
|     |     |     |     |     |     |     | Large Kernel | Matters[68] |     |     | 83.6 |
| --- | --- | --- | --- | --- | --- | --- | ------------ | ----------- | --- | --- | ---- |
intheappendix.
|     |     |     |     |     |     |     | Multipath-RefineNet[54] |     |     |     | 84.2 |
| --- | --- | --- | --- | --- | --- | --- | ----------------------- | --- | --- | --- | ---- |
Qualitativeresults:Weprovidequalitativevisualresults
|                            |     |     |     |                     |     |     | ResNet-38  | MS  | COCO[86] |     | 84.9 |
| -------------------------- | --- | --- | --- | ------------------- | --- | --- | ---------- | --- | -------- | --- | ---- |
| ofourbestASPPmodelinFig.6. |     |     |     | Asshowninthefigure, |     |     |            |     |          |     |      |
|                            |     |     |     |                     |     |     | PSPNet[95] |     |          |     | 85.4 |
ourmodelisabletosegmentobjectsverywellwithoutany
|     |     |     |     |     |     |     | IDW-CNN[83] |     |     |     | 86.3 |
| --- | --- | --- | --- | --- | --- | --- | ----------- | --- | --- | --- | ---- |
DenseCRFpost-processing.
|         |          |       |        |        |     |            | CASIA   | IVA SDN[23] |     |     | 86.6 |
| ------- | -------- | ----- | ------ | ------ | --- | ---------- | ------- | ----------- | --- | --- | ---- |
| Failure | mode: As | shown | in the | bottom | row | of Fig. 6, |         |             |     |     |      |
|         |          |       |        |        |     |            | DIS[61] |             |     |     | 86.8 |
ourmodelhasdifficultyinsegmenting(a)sofavs.chair,(b)
| diningtableandchair,and(c)rareviewofobjects. |     |     |     |     |     |     | DeepLabv3     |     |     |     | 85.7 |
| -------------------------------------------- | --- | --- | --- | --- | --- | --- | ------------- | --- | --- | --- | ---- |
|                                              |     |     |     |     |     |     | DeepLabv3-JFT |     |     |     | 86.9 |
PretrainedonCOCO:Forcomparisonwithotherstate-
of-art models, we further pretrain our best ASPP model Table7.PerformanceonPASCALVOC2012testset.
| on MS-COCO | dataset                                  | [57]. | From | the | MS-COCO | train- |     |     |     |     |     |
| ---------- | ---------------------------------------- | ----- | ---- | --- | ------- | ------ | --- | --- | --- | --- | --- |
| val minus  | minivalset,weonlyselecttheimagesthathave |       |      |     |         |        |     |     |     |     |     |
86.9%onPASCALVOC2012testset.
annotationregionslargerthan1000pixelsandcontainthe
classesdefinedinPASCALVOC2012,resultinginabout
5.Conclusion
| 60K images | for training. | Besides, |     | the MS-COCO |     | classes |     |     |     |     |     |
| ---------- | ------------- | -------- | --- | ----------- | --- | ------- | --- | --- | --- | --- | --- |
notdefinedinPASCALVOC2012arealltreatedasback- Ourproposedmodel“DeepLabv3”employsatrouscon-
groundclass. AfterpretrainingonMS-COCOdataset,our volutionwithupsampledfilterstoextractdensefeaturemaps
| proposed | model attains | performance |     | of  | 82.7% | on val set |                               |     |     |                       |     |
| -------- | ------------- | ----------- | --- | --- | ----- | ---------- | ----------------------------- | --- | --- | --------------------- | --- |
|          |               |             |     |     |       |            | andtocapturelongrangecontext. |     |     | Specifically,toencode |     |
whenusingoutput stride=8,multi-scaleinputsandadding multi-scaleinformation,ourproposedcascadedmodulegrad-
left-rightflippedimagesduringinference. Weadoptsmaller uallydoublestheatrousrateswhileourproposedatrousspa-
initiallearningrate=0.0001andsametrainingprotocolas tialpyramidpoolingmoduleaugmentedwithimage-level
inSec.4.1whenfine-tuningonPASCALVOC2012dataset. featuresprobesthefeatureswithfiltersatmultiplesampling
Testsetresultandaneffectivebootstrappingmethod: ratesandeffectivefield-of-views. Ourexperimentalresults
WenoticethatPASCALVOC2012datasetprovideshigher showthattheproposedmodelsignificantlyimprovesover
qualityofannotationsthantheaugmenteddataset[29],es- previousDeepLabversionsandachievescomparableperfor-
peciallyforthebicycleclass. Wethusfurtherfine-tuneour mancewithotherstate-of-artmodelsonthePASCALVOC
modelontheofficialPASCALVOC2012trainvalsetbe- 2012semanticimagesegmentationbenchmark.
| fore evaluating   | on the                              | test set. | Specifically, |     | our | model is |                 |     |                               |     |     |
| ----------------- | ----------------------------------- | --------- | ------------- | --- | --- | -------- | --------------- | --- | ----------------------------- | --- | --- |
| trainedwithoutput | stride=8(sothatannotationdetailsare |           |               |     |     |          |                 |     |                               |     |     |
|                   |                                     |           |               |     |     |          | Acknowledgments |     | Wewouldliketoacknowledgevalu- |     |     |
kept)andthebatchnormalizationparametersarefrozen(see
ablediscussionswithZbigniewWojna,thehelpfromChen
| Sec.4.1fordetails). |     | Besides, | insteadofperformingpixel |     |     |     |                |         |     |                 |             |
| ------------------- | --- | -------- | ------------------------ | --- | --- | --- | -------------- | ------- | --- | --------------- | ----------- |
|                     |     |          |                          |     |     |     | Sun and Andrew | Howard, |     | and the support | from Google |
hardexampleminingas[85,70],weresorttobootstrapping
MobileVisionteam.
| onhardimages. | Inparticular,weduplicatetheimagesthat |     |          |        |        |         |     |     |     |     |     |
| ------------- | ------------------------------------- | --- | -------- | ------ | ------ | ------- | --- | --- | --- | --- | --- |
| contain       | hard classes (namely                  |     | bicycle, | chair, | table, | potted- |     |     |     |     |     |
A.Effectofhyper-parameters
| plant,andsofa)inthetrainingset. |     |     |     | AsshowninFig.7,the |     |     |     |     |     |     |     |
| ------------------------------- | --- | --- | --- | ------------------ | --- | --- | --- | --- | --- | --- | --- |
simplebootstrappingmethodiseffectiveforsegmentingthe Inthissection,wefollowthesametrainingprotocolas
bicycleclass. Intheend,our‘DeepLabv3’achievestheper- inthemainpaperandexperimentwiththeeffectofsome
formanceof85.7%onthetestsetwithoutanyDenseCRF
hyper-parameters.
post-processing,asshowninTab.7. Newtrainingprotocol:Asmentionedinthemainpaper,
ModelpretrainedonJFT-300M:Motivatedbythere- wechangethetrainingprotocolin[10,11]withthreemain
centworkof[79],wefurtheremploytheResNet-101model differences:(1)largercropsize,(2)upsamplinglogitsduring
which has been pretraind on both ImageNet and the JFT- training,and(3)fine-tuningbatchnormalization. Here,we
300M dataset [34, 13, 79], resulting in a performance of quantitativelymeasuretheeffectofthechanges. Asshown

Figure6.VisualizationresultsonthevalsetwhenemployingourbestASPPmodel.Thelastrowshowsafailuremode.

|     |     |     |     |     |     |     | CropSize | UL  | BN mIOU |
| --- | --- | --- | --- | --- | --- | --- | -------- | --- | ------- |
(cid:88) (cid:88)
|     |     |     |     |     |     |     | 513 |          | 77.21 |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | ----- |
|     |     |     |     |     |     |     | 513 | (cid:88) | 75.95 |
(cid:88)
|     |     |     |     |     |     |     | 513 |     | 76.01          |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | -------------- |
|     |     |     |     |     |     |     | 321 |     | (cid:88) 67.22 |
Table8.Effectofhyper-parametersduringtrainingonPASCAL
|          |     |         |                     |     |                    | VOC2012valsetatoutput |     | stride=16. | UL:UpsamplingLogits. |
| -------- | --- | ------- | ------------------- | --- | ------------------ | --------------------- | --- | ---------- | -------------------- |
| (a)Image |     | (b)G.T. | (c)w/obootstrapping |     | (d)w/bootstrapping |                       |     |            |                      |
Figure7.Bootstrappingonhardimagesimprovessegmentation BN:Fine-tuningbatchnormalization.
accuracyforrareandfinelyannotatedclassessuchasbicycle.
|     |     |     |     |     |     |     |     | batchsize | mIOU |
| --- | --- | --- | --- | --- | --- | --- | --- | --------- | ---- |
in Tab. 8, DeepLabv3 attains the performance of 77.21% 4 64.43
| onthePASCALVOC2012valset[20]whenadoptingthe |     |     |     |     |     |     |     | 8   | 75.76 |
| ------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | ----- |
new training protocol setting as in the main paper. When 12 76.49
| trainingDeepLabv3withoutfine-tuningthebatchnormal- |     |     |     |     |     |     |     | 16  | 77.21 |
| -------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | ----- |
ization, the performance drops to 75.95%. If we do not Table9.EffectofbatchsizeonPASCALVOC2012valset.Weem-
upsamplethelogitsduringtraining(andinsteaddownsam- ployoutput stride=16duringbothtrainingandevaluation.Large
plethegroundtruths),theperformancedecreasesto76.01%. batchsizeisrequiredwhiletrainingthemodelwithfine-tuningthe
Furthermore,ifweemploysmallervalueofcropsize(i.e., batchnormalizationparameters.
321asin[10,11]),theperformancesignificantlydecreases
to67.22%,demonstratingthatboundaryeffectresultedfrom trainoutput stride evaloutput stride mIOU
smallcropsizehurtstheperformanceofDeepLabv3which
|                      |              |       |               |              |          |     | 8   |     | 16 74.45 |
| -------------------- | ------------ | ----- | ------------- | ------------ | -------- | --- | --- | --- | -------- |
| employs              | large atrous | rates | in the Atrous | Spatial      | Pyramid  |     |     |     |          |
|                      |              |       |               |              |          |     | 16  |     | 16 77.21 |
| Pooling(ASPP)module. |              |       |               |              |          |     | 32  |     | 16 75.90 |
| Varying              | batch        | size: | Since it      | is important | to train |     |     |     |          |
|                      |              |       |               |              |          |     | 8   |     | 8 75.62  |
DeepLabv3 with fine-tuning the batch normalization, we 16 8 78.51
furtherexperimentwiththeeffectofdifferentbatchsizes. 32 8 75.75
AsshowninTab.9,employingsmallbatchsizeisinefficient Table10.Effectofoutput strideonPASCALVOC2012valset.
to train the model, while using larger batch size leads to Employingoutput stride=16duringtrainingleadstobetterperfor-
| betterperformance. |         |                |           |        |                  | manceforbothevaloutput |     | stride=8and16. |     |
| ------------------ | ------- | -------------- | --------- | ------ | ---------------- | ---------------------- | --- | -------------- | --- |
| Output             | stride: | The value      | of output | stride | determines       |                        |     |                |     |
| the output         | feature | map resolution | and       | in     | turn affects the |                        |     |                |     |
output stride=8duringevaluation.
| largestbatchsizewecoulduseduringtraining. |     |     |     |     | InTab.10, |     |     |     |     |
| ----------------------------------------- | --- | --- | --- | --- | --------- | --- | --- | --- | --- |
wequantitativelymeasuretheeffectofemployingdifferent
B.Asynchronoustraining
output stridevaluesduringbothtrainingandevaluationon
| thePASCALVOC2012valset. |     |     | Wefirstfixtheevaluation |     |     |     |     |     |     |
| ----------------------- | --- | --- | ----------------------- | --- | --- | --- | --- | --- | --- |
Inthissection,weexperimentDeepLabv3withTensor-
| output stride | = 16, | vary | the training | output | stride and fit |                              |     |     |                      |
| ------------- | ----- | ---- | ------------ | ------ | -------------- | ---------------------------- | --- | --- | -------------------- |
|               |       |      |              |        |                | Flowasynchronoustraining[1]. |     |     | Wemeasuretheeffectof |
thelargestpossiblebatchsizeforallthesettings(weareable trainingthemodelwithmultiplereplicasonPASCALVOC
| tofitbatchsize6,16,and24fortrainingoutput |     |     |     |     | strideequal |                                  |     |     |                    |
| ----------------------------------------- | --- | --- | --- | --- | ----------- | -------------------------------- | --- | --- | ------------------ |
|                                           |     |     |     |     |             | 2012semanticsegmentationdataset. |     |     | Ourbaselineemploys |
to8,16,and32,respectively). Asshowninthetoprowsof simplyonereplicaandrequirestrainingtime3.65dayswith
| Tab.10,employingtrainingoutput |     |     |     | stride = | 8onlyattains |     |     |     |     |
| ------------------------------ | --- | --- | --- | -------- | ------------ | --- | --- | --- | --- |
aK80GPU.AsshowninTab.11,wefoundthattheperfor-
theperformanceof74.45%becausewecouldnotfitlarge
manceofusingmultiplereplicasdoesnotdropcompared
batch size in this setting which degrades the performance tothebaseline. However,trainingtimewith32replicasis
| whilefine-tuningthebatchnormalizationparameters. |     |     |     |     | When |     |     |     |     |
| ------------------------------------------------ | --- | --- | --- | --- | ---- | --- | --- | --- | --- |
significantlyreducedto2.74hours.
|           |          | output | stride = | 32, |                 |     |     |     |     |
| --------- | -------- | ------ | -------- | --- | --------------- | --- | --- | --- | --- |
| employing | training |        |          | we  | could fit large |     |     |     |     |
batchsizebutwelosefeaturemapdetails.Ontheotherhand, C.DeepLabv3onCityscapesdataset
| employingtrainingoutput |     |     | stride=16strikesthebesttrade- |     |     |     |     |     |     |
| ----------------------- | --- | --- | ----------------------------- | --- | --- | --- | --- | --- | --- |
offandleadstothebestperformance. Inthebottomrows Cityscapes[14]isalarge-scaledatasetcontaininghigh
of Tab. 10, we increase the evaluation output stride = 8. qualitypixel-levelannotationsof5000images(2975,500,
Allsettingsimprovetheperformanceexcepttheonewhere and 1525 for the training, validation, and test sets respec-
training output stride = 32. We hypothesize that we lose tively)andabout20000coarselyannotatedimages. Follow-
toomuchfeaturemapdetailsduringtraining,andthusthe ingtheevaluationprotocol[14],19semanticlabelsareused
modelcouldnotrecoverthedetailsevenwhenemploying forevaluationwithoutconsideringthevoidlabel.

|     | numreplicas |     | mIOU  | relativetrainingtime |       |     | Method               |             | Coarse | mIOU |
| --- | ----------- | --- | ----- | -------------------- | ----- | --- | -------------------- | ----------- | ------ | ---- |
|     |             | 1   | 77.21 |                      | 1.00x |     | DeepLabv2-CRF[11]    |             |        | 70.4 |
|     |             | 2   | 77.15 |                      | 0.50x |     | DeepLayerCascade[52] |             |        | 71.1 |
|     |             | 4   | 76.79 |                      | 0.25x |     | ML-CRNN[21]          |             |        | 71.2 |
|     |             | 8   | 77.02 |                      | 0.13x |     | Adelaide             | context[55] |        | 71.6 |
|     |             | 16  | 77.18 |                      | 0.06x |     | FRRN[70]             |             |        | 71.8 |
(cid:88)
|     |     | 32  | 76.69 |     | 0.03x |     | LRR-4x[25]    |     |     | 71.8 |
| --- | --- | --- | ----- | --- | ----- | --- | ------------- | --- | --- | ---- |
|     |     |     |       |     |       |     | RefineNet[54] |     |     | 73.6 |
Table11.EvaluationperformanceonPASCALVOC2012valset
| whenadoptingasynchronoustraining. |     |       |      |     |           |     | FoveaNet[51]                |     |     | 74.1 |
| --------------------------------- | --- | ----- | ---- | --- | --------- | --- | --------------------------- | --- | --- | ---- |
|                                   |     |       |      |     |           |     | LadderDenseNet[46]          |     |     | 74.3 |
|                                   |     |       |      |     |           |     | PEARL[42]                   |     |     | 75.4 |
|                                   |     | OS=16 | OS=8 | MS  | Flip mIOU |     |                             |     |     |      |
|                                   |     |       |      |     |           |     | Global-Local-Refinement[93] |     |     | 77.3 |
(cid:88)
|     |     |     |          |          | 77.23    |     | SAC multiple[94] |            |          | 78.1 |
| --- | --- | --- | -------- | -------- | -------- | --- | ---------------- | ---------- | -------- | ---- |
|     |     |     | (cid:88) |          | 77.82    |     |                  |            | (cid:88) |      |
|     |     |     |          |          |          |     | SegModel[75]     |            |          | 79.2 |
|     |     |     | (cid:88) | (cid:88) | 79.06    |     |                  |            | (cid:88) |      |
|     |     |     |          |          |          |     | TuSimple         | Coarse[84] |          | 80.1 |
|     |     |     | (cid:88) | (cid:88) | (cid:88) |     |                  |            |          |      |
|     |     |     |          |          | 79.30    |     | Netwarp[24]      |            | (cid:88) | 80.5 |
(cid:88)
Table12.DeepLabv3ontheCityscapesvalsetwhentrainedwith ResNet-38[86] 80.6
only train fine set. OS: output stride. MS: Multi-scale inputs PSPNet[95] (cid:88) 81.2
duringinference.Flip:Addingleft-rightflippedinputs.
|     |     |     |     |     |     |     | DeepLabv3             |               | (cid:88)  | 81.3        |
| --- | --- | --- | --- | --- | --- | --- | --------------------- | ------------- | --------- | ----------- |
|     |     |     |     |     |     |     | Table 13. Performance | on Cityscapes | test set. | Coarse: Use |
WefirstevaluatetheproposedDeepLabv3modelonthe train extraset(coarseannotations)aswell.Onlyafewtopmodels
validation set when training with only 2975 images (i.e., withknownreferencesarelistedinthistable.
train fineset).Weadoptthesametrainingprotocolasbefore
| except | that | we employ |         | 90K training | iterations, | crop size    |                                              |     |     |           |
| ------ | ---- | --------- | ------- | ------------ | ----------- | ------------ | -------------------------------------------- | --- | --- | --------- |
|        |      |           |         |              |             |              | [3] V.Badrinarayanan,A.Kendall,andR.Cipolla. |     |     | Segnet: A |
| equal  | to   | 769, and  | running | inference    | on the      | whole image, |                                              |     |     |           |
deepconvolutionalencoder-decoderarchitectureforimage
| insteadofontheoverlappedregionsasin[11]. |     |     |     |     |     | Asshown |               |                        |     |     |
| ---------------------------------------- | --- | --- | --- | --- | --- | ------- | ------------- | ---------------------- | --- | --- |
|                                          |     |     |     |     |     |         | segmentation. | arXiv:1511.00561,2015. |     |     |
inTab.12,DeepLabv3attainstheperformanceof77.23% [4] A.Brandt. Multi-leveladaptivesolutionstoboundary-value
whenevaluatingatoutput stride=16.Evaluatingthemodel problems. Mathematicsofcomputation,31(138):333–390,
| atoutput |     | stride = | 8improvestheperformanceto77.82%. |     |     |     | 1977. |     |     |     |
| -------- | --- | -------- | -------------------------------- | --- | --- | --- | ----- | --- | --- | --- |
Whenweemploymulti-scaleinputs(wecouldfitscales= [5] W.L.Briggs,V.E.Henson,andS.F.McCormick.Amultigrid
{0.75,1,1.25} on a K40 GPU) and add left-right flipped tutorial. SIAM,2000.
inputs,themodelachieves79.30%. [6] W.Byeon, T.M.Breuel, F.Raue, andM.Liwicki. Scene
In order to compete with other state-of-art models, we labelingwithlstmrecurrentneuralnetworks. InCVPR,2015.
|         |       |           |           |        |                 |             | [7] H.Caesar,J.Uijlings,andV.Ferrari. |                        | COCO-Stuff: | Thing |
| ------- | ----- | --------- | --------- | ------ | --------------- | ----------- | ------------------------------------- | ---------------------- | ----------- | ----- |
| further | train | DeepLabv3 |           | on the | trainval coarse | set (i.e.,  |                                       |                        |             |       |
|         |       |           |           |        |                 |             | andstuffclassesincontext.             | arXiv:1612.03716,2016. |             |       |
| the     | 3475  | finely    | annotated | images | and the         | extra 20000 |                                       |                        |             |       |
coarselyannotatedimages). Weadoptmorescalesandfiner [8] S.ChandraandI.Kokkinos. Fast,exactandmulti-scalein-
ferenceforsemanticimagesegmentationwithdeepGaussian
| output | strideduringinference. |     |     | Inparticular,weperformin- |     |     |                              |     |     |     |
| ------ | ---------------------- | --- | --- | ------------------------- | --- | --- | ---------------------------- | --- | --- | --- |
|        |                        |     |     |                           |     |     | CRFs. arXiv:1603.08358,2016. |     |     |     |
ferencewithscales={0.75,1,1.25,1.5,1.75,2}andeval-
[9] L.-C.Chen,J.T.Barron,G.Papandreou,K.Murphy,andA.L.
uationoutput stride=4withCPUs,whichcontributesextra Yuille. Semanticimagesegmentationwithtask-specificedge
0.8%and0.1%respectivelyonthevalidationsetcompared
detectionusingcnnsandadiscriminativelytraineddomain
| tousingonlythreescalesandoutput |     |     |     |     | stride=8. | Intheend, |            |              |     |     |
| ------------------------------- | --- | --- | --- | --- | --------- | --------- | ---------- | ------------ | --- | --- |
|                                 |     |     |     |     |           |           | transform. | InCVPR,2016. |     |     |
asshowninTab.13,ourproposedDeepLabv3achievesthe [10] L.-C.Chen,G.Papandreou,I.Kokkinos,K.Murphy,andA.L.
performanceof81.3%onthetestset. Someresultsonval Yuille.Semanticimagesegmentationwithdeepconvolutional
setarevisualizedinFig.8. netsandfullyconnectedcrfs. InICLR,2015.
[11] L.-C.Chen,G.Papandreou,I.Kokkinos,K.Murphy,andA.L.
References Yuille. Deeplab: Semanticimagesegmentationwithdeep
convolutionalnets,atrousconvolution,andfullyconnected
arXiv:1606.00915,2016.
| [1] | M. Abadi, | A.  | Agarwal, | et al. | Tensorflow: | Large-scale | crfs. |     |     |     |
| --- | --------- | --- | -------- | ------ | ----------- | ----------- | ----- | --- | --- | --- |
machine learning on heterogeneous distributed systems. [12] L.-C.Chen,Y.Yang,J.Wang,W.Xu,andA.L.Yuille. At-
arXiv:1603.04467,2016. tentiontoscale:Scale-awaresemanticimagesegmentation.
| [2] | A.Adams,J.Baek,andM.A.Davis. |     |     |     | Fasthigh-dimensional |     | InCVPR,2016. |     |     |     |
| --- | ---------------------------- | --- | --- | --- | -------------------- | --- | ------------ | --- | --- | --- |
filteringusingthepermutohedrallattice. InEurographics, [13] F.Chollet.Xception:Deeplearningwithdepthwiseseparable
|     | 2010. |     |     |     |     |     | convolutions. | arXiv:1610.02357,2016. |     |     |
| --- | ----- | --- | --- | --- | --- | --- | ------------- | ---------------------- | --- | --- |

Figure8.VisualizationresultsonCityscapesvalsetwhentrainingwithonlytrain fineset.

[14] M.Cordts,M.Omran,S.Ramos,T.Rehfeld,M.Enzweiler, [35] S.HochreiterandJ.Schmidhuber. Longshort-termmemory.
R. Benenson, U. Franke, S. Roth, and B. Schiele. The Neuralcomputation,9(8):1735–1780,1997.
cityscapesdatasetforsemanticurbansceneunderstanding.In
|     |     |     |     |     | [36] M. Holschneider, |     | R. Kronland-Martinet, | J.  | Morlet, and |
| --- | --- | --- | --- | --- | --------------------- | --- | --------------------- | --- | ----------- |
CVPR,2016. P.Tchamitchian. Areal-timealgorithmforsignalanalysis
[15] J.Dai,K.He,andJ.Sun. Convolutionalfeaturemaskingfor withthehelpofthewavelettransform. InWavelets: Time-
jointobjectandstuffsegmentation. arXiv:1412.1283,2014. FrequencyMethodsandPhaseSpace,pages289–297.1989.
[16] J.Dai,K.He,andJ.Sun.Boxsup:Exploitingboundingboxes [37] J.Huang,V.Rathod,C.Sun,M.Zhu,A.Korattikara,A.Fathi,
tosuperviseconvolutionalnetworksforsemanticsegmenta- I.Fischer,Z.Wojna,Y.Song,S.Guadarrama,andK.Murphy.
tion. InICCV,2015. Speed/accuracytrade-offsformodernconvolutionalobject
|              |     |        |         |                       | detectors. | InCVPR,2017. |     |     |     |
| ------------ | --- | ------ | ------- | --------------------- | ---------- | ------------ | --- | --- | --- |
| [17] J. Dai, | Y.  | Li, K. | He, and | J. Sun. R-fcn: Object |            |              |     |     |     |
detection via region-based fully convolutional networks. [38] S.IoffeandC.Szegedy. Batchnormalization:Accelerating
arXiv:1605.06409,2016. deep network training by reducing internal covariate shift.
[18] J.Dai,H.Qi,Y.Xiong,Y.Li,G.Zhang,H.Hu,andY.Wei. arXiv:1502.03167,2015.
arXiv:1703.06211,
Deformable convolutional networks. [39] M.A.Islam,M.Rochan,N.D.Bruce,andY.Wang. Gated
| 2017.                    |     |     |                                |     | feedbackrefinementnetworkfordenseimagelabeling. |     |     |     | In  |
| ------------------------ | --- | --- | ------------------------------ | --- | ----------------------------------------------- | --- | --- | --- | --- |
| [19] D.EigenandR.Fergus. |     |     | Predictingdepth,surfacenormals |     | CVPR,2017.                                      |     |     |     |     |
andsemanticlabelswithacommonmulti-scaleconvolutional
|     |     |     |     |     | [40] S.D.Jain,B.Xiong,andK.Grauman. |     |     | Fusionseg: | Learn- |
| --- | --- | --- | --- | --- | ----------------------------------- | --- | --- | ---------- | ------ |
architecture. arXiv:1411.4734,2014. ingtocombinemotionandappearanceforfullyautomatic
[20] M. Everingham, S. M. A. Eslami, L. V. Gool, C. K. I. segmentionofgenericobjectsinvideos. InCVPR,2017.
Williams,J.Winn,andA.Zisserma. Thepascalvisualobject [41] V.Jampani,M.Kiefel,andP.V.Gehler.Learningsparsehigh
| classeschallenge |     | aretrospective. |     | IJCV,2014. |     |     |     |     |     |
| ---------------- | --- | --------------- | --- | ---------- | --- | --- | --- | --- | --- |
dimensionalfilters:Imagefiltering,densecrfsandbilateral
[21] H. Fan, X. Mei, D. Prokhorov, and H. Ling. Multi-level neuralnetworks. InCVPR,2016.
contextual rnns with attention model for scene labeling. [42] X.Jin, X.Li, H.Xiao, X.Shen, Z.Lin, J.Yang, Y.Chen,
arXiv:1607.02537,2016. J.Dong, L.Liu, Z.Jie, J.Feng, andS.Yan. Videoscene
[22] C.Farabet,C.Couprie,L.Najman,andY.LeCun. Learning parsingwithpredictivefeaturelearning. InICCV,2017.
hierarchicalfeaturesforscenelabeling. PAMI,2013. [43] P.Kohli,P.H.Torr,etal. Robusthigherorderpotentialsfor
[23] J.Fu,J.Liu,Y.Wang,andH.Lu. Stackeddeconvolutional enforcinglabelconsistency. IJCV,82(3):302–324,2009.
arXiv:1708.04943,2017.
networkforsemanticsegmentation. [44] S.KongandC.Fowlkes. Recurrentsceneparsingwithper-
[24] R.Gadde,V.Jampani,andP.V.Gehler. Semanticvideocnns spectiveunderstandingintheloop. arXiv:1705.07238,2017.
throughrepresentationwarping. InICCV,2017. [45] P. Kra¨henbu¨hl and V. Koltun. Efficient inference in fully
[25] G.GhiasiandC.C.Fowlkes. Laplacianreconstructionand connectedcrfswithgaussianedgepotentials. InNIPS,2011.
refinement for semantic segmentation. arXiv:1605.02264, [46] I.Kresˇo,S.Sˇegvic´,andJ.Krapac. Ladder-styledensenets
| 2016. |     |     |     |     | forsemanticsegmentationoflargenaturalimages. |     |     |     | InICCV |
| ----- | --- | --- | --- | --- | -------------------------------------------- | --- | --- | --- | ------ |
[26] A. Giusti, D. Ciresan, J. Masci, L. Gambardella, and CVRSUADworkshop,2017.
J.Schmidhuber. Fastimagescanningwithdeepmax-pooling [47] A. Krizhevsky, I. Sutskever, and G. E. Hinton. Imagenet
convolutionalneuralnetworks. InICIP,2013. classificationwithdeepconvolutionalneuralnetworks. In
| [27] S.Gould,R.Fulton,andD.Koller. |     |     |     | Decomposingascene | NIPS,2012. |     |     |     |     |
| ---------------------------------- | --- | --- | --- | ----------------- | ---------- | --- | --- | --- | --- |
InICCV.
intogeometricandsemanticallyconsistentregions. [48] L.Ladicky,C.Russell,P.Kohli,andP.H.Torr. Associative
IEEE,2009. hierarchical crfs for object class image segmentation. In
| [28] K.GraumanandT.Darrell. |     |     | Thepyramidmatchkernel:Dis- |     | ICCV,2009. |     |     |     |     |
| --------------------------- | --- | --- | -------------------------- | --- | ---------- | --- | --- | --- | --- |
criminativeclassificationwithsetsofimagefeatures.InICCV,
|       |     |     |     |     | [49] S.Lazebnik,C.Schmid,andJ.Ponce.                   |     |     | Beyondbagsoffea- |     |
| ----- | --- | --- | --- | --- | ------------------------------------------------------ | --- | --- | ---------------- | --- |
| 2005. |     |     |     |     | tures:Spatialpyramidmatchingforrecognizingnaturalscene |     |     |                  |     |
[29] B.Hariharan,P.Arbela´ez,L.Bourdev,S.Maji,andJ.Malik. categories. InCVPR,2006.
| Semanticcontoursfrominversedetectors. |     |     |     | InICCV,2011. |                |     |                      |               |       |
| ------------------------------------- | --- | --- | --- | ------------ | -------------- | --- | -------------------- | ------------- | ----- |
|                                       |     |     |     |              | [50] Y. LeCun, | B.  | Boser, J. S. Denker, | D. Henderson, | R. E. |
[30] B.Hariharan,P.Arbela´ez,R.Girshick,andJ.Malik. Hyper- Howard, W.Hubbard, andL.D.Jackel. Backpropagation
columnsforobjectsegmentationandfine-grainedlocalization. appliedtohandwrittenzipcoderecognition. Neuralcomputa-
| InCVPR,2015. |     |     |     |     | tion,1(4):541–551,1989. |     |     |     |     |
| ------------ | --- | --- | --- | --- | ----------------------- | --- | --- | --- | --- |
[31] K.He,X.Zhang,S.Ren,andJ.Sun.Spatialpyramidpooling
|     |     |     |     |     | [51] X. Li, | Z. Jie, | W. Wang, C. Liu, J. Yang, | X.  | Shen, Z. Lin, |
| --- | --- | --- | --- | --- | ----------- | ------- | ------------------------- | --- | ------------- |
in deep convolutional networks for visual recognition. In Q.Chen,S.Yan,andJ.Feng. Foveanet:Perspective-aware
| ECCV,2014.                        |     |     |     |                      | urbansceneparsing.                       |     | arXiv:1708.02421,2017. |     |              |
| --------------------------------- | --- | --- | --- | -------------------- | ---------------------------------------- | --- | ---------------------- | --- | ------------ |
| [32] K.He,X.Zhang,S.Ren,andJ.Sun. |     |     |     | Deepresiduallearning |                                          |     |                        |     |              |
|                                   |     |     |     |                      | [52] X.Li,Z.Liu,P.Luo,C.C.Loy,andX.Tang. |     |                        |     | Notallpixels |
arXiv:1512.03385,2015.
forimagerecognition. areequal:Difficulty-awaresemanticsegmentationviadeep
[33] X.He,R.S.Zemel,andM.Carreira-Perpindn. Multiscale layercascade. arXiv:1704.01344,2017.
conditionalrandomfieldsforimagelabeling. InCVPR,2004. [53] X.Liang, X.Shen, D.Xiang, J.Feng, L.Lin, andS.Yan.
[34] G.Hinton,O.Vinyals,andJ.Dean. Distillingtheknowledge Semantic object parsing with local-global long short-term
inaneuralnetwork. InNIPS,2014. memory. arXiv:1511.04510,2015.

[54] G.Lin, A.Milan, C.Shen, andI.Reid. Refinenet: Multi- detectionusingconvolutionalnetworks. arXiv:1312.6229,
pathrefinementnetworkswithidentitymappingsforhigh- 2013.
resolutionsemanticsegmentation. arXiv:1611.06612,2016. [75] F.Shen,R.Gan,S.Yan,andG.Zeng.Semanticsegmentation
[55] G. Lin, C. Shen, I. Reid, et al. Efficient piecewise train- viastructuredpatchprediction,contextcrfandguidancecrf.
ing of deep structured models for semantic segmentation. InCVPR,2017.
arXiv:1504.01013,2015. [76] J.Shotton,J.Winn,C.Rother,andA.Criminisi. Textonboost
[56] T.-Y.Lin,P.Dolla´r,R.Girshick,K.He,B.Hariharan,and forimageunderstanding:Multi-classobjectrecognitionand
S.Belongie. Featurepyramidnetworksforobjectdetection. segmentationbyjointlymodelingtexture,layout,andcontext.
arXiv:1612.03144,2016. IJCV,2009.
[57] T.-Y.Lin,M.Maire,S.Belongie,J.Hays,P.Perona,D.Ra- [77] A.Shrivastava,R.Sukthankar,J.Malik,andA.Gupta. Be-
manan,P.Dolla´r,andC.L.Zitnick. MicrosoftCOCO:Com- yondskipconnections:Top-downmodulationforobjectde-
monobjectsincontext. InECCV,2014. tection. arXiv:1612.06851,2016.
[58] W.Liu,A.Rabinovich,andA.C.Berg. Parsenet: Looking [78] K.SimonyanandA. Zisserman. Verydeep convolutional
widertoseebetter. arXiv:1506.04579,2015. networksforlarge-scaleimagerecognition. InICLR,2015.
[59] Z.Liu,X.Li,P.Luo,C.C.Loy,andX.Tang.Semanticimage [79] C.Sun,A.Shrivastava,S.Singh,andA.Gupta. Revisiting
segmentationviadeepparsingnetwork. InICCV,2015. unreasonableeffectivenessofdataindeeplearningera. In
[60] J.Long,E.Shelhamer,andT.Darrell. Fullyconvolutional ICCV,2017.
networksforsemanticsegmentation. InCVPR,2015. [80] H. Sun, D. Xie, and S. Pu. Mixed context networks for
[61] P.Luo,G.Wang,L.Lin,andX.Wang. Deepduallearning semanticsegmentation. arXiv:1610.05854,2016.
forsemanticimagesegmentation. InICCV,2017. [81] D.Terzopoulos. Imageanalysisusingmultigridrelaxation
[62] M.Mostajabi,P.Yadollahpour,andG.Shakhnarovich. Feed- methods. TPAMI,(2):129–139,1986.
forwardsemanticsegmentationwithzoom-outfeatures. In [82] R.Vemulapalli,O.Tuzel,M.-Y.Liu,andR.Chellappa. Gaus-
CVPR,2015. sianconditionalrandomfieldnetworkforsemanticsegmenta-
[63] R.Mottaghi,X.Chen,X.Liu,N.-G.Cho,S.-W.Lee,S.Fidler, tion. InCVPR,2016.
R. Urtasun, and A. Yuille. The role of context for object [83] G.Wang,P.Luo,L.Lin,andX.Wang. Learningobjectinter-
detectionandsemanticsegmentationinthewild. InCVPR, actionsanddescriptionsforsemanticimagesegmentation. In
2014. CVPR,2017.
[64] H.Noh,S.Hong,andB.Han. Learningdeconvolutionnet- [84] P.Wang,P.Chen,Y.Yuan,D.Liu,Z.Huang,X.Hou,and
workforsemanticsegmentation. InICCV,2015. G.Cottrell. Understandingconvolutionforsemanticsegmen-
[65] G. Papandreou, L.-C. Chen, K. Murphy, and A. L. Yuille. tation. arXiv:1702.08502,2017.
Weakly-andsemi-supervisedlearningofadcnnforsemantic [85] Z. Wu, C. Shen, and A. van den Hengel. Bridging
imagesegmentation. InICCV,2015. category-level and instance-level semantic image segmen-
[66] G.Papandreou, I.Kokkinos, andP.-A.Savalle. Modeling tation. arXiv:1605.06885,2016.
local and global deformations in deep learning: Epitomic [86] Z. Wu, C. Shen, and A. van den Hengel. Wider or
convolution,multipleinstancelearning,andslidingwindow deeper: Revisitingtheresnetmodelforvisualrecognition.
detection. InCVPR,2015. arXiv:1611.10080,2016.
[67] G.PapandreouandP.Maragos. Multigridgeometricactive [87] F.Xia,P.Wang,L.-C.Chen,andA.L.Yuille. Zoombetter
contourmodels. TIP,16(1):229–240,2007. toseeclearer:Huamnpartsegmentationwithautozoomnet.
[68] C.Peng,X.Zhang,G.Yu,G.Luo,andJ.Sun. Largekernel arXiv:1511.06881,2015.
matters–improvesemanticsegmentationbyglobalconvolu- [88] Z.Yan,H.Zhang,Y.Jia,T.Breuel,andY.Yu.Combiningthe
tionalnetwork. arXiv:1703.02719,2017. bestofconvolutionallayersandrecurrentlayers: Ahybrid
[69] P.PinheiroandR.Collobert. Recurrentconvolutionalneural networkforsemanticsegmentation. arXiv:1603.04871,2016.
networksforscenelabeling. InICML,2014. [89] J.Yao,S.Fidler,andR.Urtasun. Describingthesceneasa
[70] T. Pohlen, A. Hermans, M. Mathias, and B. Leibe. Full- whole:Jointobjectdetection,sceneclassificationandseman-
resolution residual networks for semantic segmentation in ticsegmentation. InCVPR,2012.
streetscenes. arXiv:1611.08323,2016. [90] F. Yu and V. Koltun. Multi-scale context aggregation by
[71] O.Ronneberger,P.Fischer,andT.Brox.U-net:Convolutional dilatedconvolutions. InICLR,2016.
networksforbiomedicalimagesegmentation. InMICCAI, [91] S.ZagoruykoandN.Komodakis. Wideresidualnetworks.
2015. arXiv:1605.07146,2016.
[72] O.Russakovsky,J.Deng,H.Su,J.Krause,S.Satheesh,S.Ma, [92] M.D.Zeiler,G.W.Taylor,andR.Fergus. Adaptivedeconvo-
Z.Huang,A.Karpathy,A.Khosla,M.Bernstein,A.C.Berg, lutionalnetworksformidandhighlevelfeaturelearning. In
andL.Fei-Fei. ImageNetLargeScaleVisualRecognition ICCV,2011.
Challenge. IJCV,2015. [93] R.Zhang,S.Tang,M.Lin,J.Li,andS.Yan. Global-residual
[73] A.G.SchwingandR.Urtasun. Fullyconnecteddeepstruc- andlocal-boundaryrefinementnetworksforrectifyingscene
turednetworks. arXiv:1503.02351,2015. parsingpredictions. IJCAI,2017.
[74] P.Sermanet,D.Eigen,X.Zhang,M.Mathieu,R.Fergus,and [94] R.Zhang,S.Tang,Y.Zhang,J.Li,andS.Yan.Scale-adaptive
Y.LeCun. Overfeat:Integratedrecognition,localizationand convolutionsforsceneparsing. InICCV,2017.

| [95] H.Zhao,J.Shi,X.Qi,X.Wang,andJ.Jia. |                        |                    | Pyramidscene |
| --------------------------------------- | ---------------------- | ------------------ | ------------ |
| parsingnetwork.                         | arXiv:1612.01105,2016. |                    |              |
| [96] S. Zheng,                          | S. Jayasumana,         | B. Romera-Paredes, | V. Vineet,   |
| Z.Su,D.Du,C.Huang,andP.Torr.            |                        | Conditionalrandom  |              |
| fieldsasrecurrentneuralnetworks.        |                        | InICCV,2015.       |              |
[97] B.Zhou,H.Zhao,X.Puig,S.Fidler,A.Barriuso,andA.Tor-
InCVPR,2017.
| ralba. | Sceneparsingthroughade20kdataset. |     |     |
| ------ | --------------------------------- | --- | --- |

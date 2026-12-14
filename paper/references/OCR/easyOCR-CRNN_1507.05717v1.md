An End-to-End Trainable Neural Network for Image-based Sequence
|     | Recognition | and Its | Application | to Scene | Text | Recognition |     |     |     |
| --- | ----------- | ------- | ----------- | -------- | ---- | ----------- | --- | --- | --- |
BaoguangShi,XiangBaiandCongYao
SchoolofElectronicInformationandCommunications
HuazhongUniversityofScienceandTechnology,Wuhan,China
|     | {shibaoguang,xbai}@hust.edu.cn, |     |     | yaocong2010@gmail.com |     |     |     |     |     |
| --- | ------------------------------- | --- | --- | --------------------- | --- | --- | --- | --- | --- |
5102 luJ 12  ]VC.sc[  1v71750.7051:viXra
Abstract
|             |                      |     |              | sual objects, | such as scene  | text,        | handwriting  | and         | musical   |
| ----------- | -------------------- | --- | ------------ | ------------- | -------------- | ------------ | ------------ | ----------- | --------- |
|             |                      |     |              | score, tend   | to occur in    | the form     | of sequence, | not         | in isola- |
|             |                      |     |              | tion. Unlike  | general object | recognition, |              | recognizing | such      |
| Image-based | sequence recognition | has | been a long- |               |                |              |              |             |           |
standing research topic in computer vision. In this pa- sequence-like objects often requires the system to predict
per, we investigate the problem of scene text recognition, a series of object labels, instead of a single label. There-
which is among the most important and challenging tasks fore, recognition of such objects can be naturally cast as a
in image-based sequence recognition. A novel neural net- sequencerecognitionproblem. Anotheruniquepropertyof
work architecture, which integrates feature extraction, se- sequence-like objects is that their lengths may vary drasti-
quence modeling and transcription into a unified frame- cally. For instance, English words can either consist of 2
work, is proposed. Compared with previous systems for characterssuchas“OK”or15characterssuchas“congrat-
|     |     |     |     | ulations”. | Consequently,themostpopulardeepmodelslike |     |     |     |     |
| --- | --- | --- | --- | ---------- | ----------------------------------------- | --- | --- | --- | --- |
scenetextrecognition,theproposedarchitecturepossesses
four distinctive properties: (1) It is end-to-end trainable, DCNN[25,26]cannotbedirectlyappliedtosequencepre-
incontrasttomostoftheexistingalgorithmswhosecompo- diction, since DCNN models often operate on inputs and
nentsareseparatelytrainedandtuned.(2)Itnaturallyhan- outputs with fixed dimensions, and thus are incapable of
dlessequencesinarbitrarylengths,involvingnocharacter producingavariable-lengthlabelsequence.
segmentationorhorizontalscalenormalization.(3)Itisnot Someattemptshavebeenmadetoaddressthisproblem
confinedtoanypredefinedlexiconandachievesremarkable for a specific sequence-like object (e.g. scene text). For
performancesinbothlexicon-freeandlexicon-basedscene example, the algorithms in [35, 8] firstly detect individual
textrecognitiontasks. (4)Itgeneratesaneffectiveyetmuch charactersandthenrecognizethesedetectedcharacterswith
smaller model, which is more practical for real-world ap- DCNN models, which are trained using labeled character
images. Suchmethodsoftenrequiretrainingastrongchar-
| plication scenarios. | The experiments | on standard | bench- |     |     |     |     |     |     |
| -------------------- | --------------- | ----------- | ------ | --- | --- | --- | --- | --- | --- |
marks, including the IIIT-5K, Street View Text and ICDAR acter detector for accurately detecting and cropping each
datasets,demonstratethesuperiorityoftheproposedalgo- character out from the original word image. Some other
rithmoverthepriorarts.Moreover,theproposedalgorithm approaches (such as [22]) treat scene text recognition as
performswellinthetaskofimage-basedmusicscorerecog- an image classification problem, and assign a class label
|     |     |     |     | to each English | word | (90K words | in  | total). It turns | out a |
| --- | --- | --- | --- | --------------- | ---- | ---------- | --- | ---------------- | ----- |
nition,whichevidentlyverifiesthegeneralityofit.
|     |     |     |     | large trained | model with        | a huge | number | of classes,        | which |
| --- | --- | --- | --- | ------------- | ----------------- | ------ | ------ | ------------------ | ----- |
|     |     |     |     | is difficult  | to be generalized | to     | other  | types of sequence- |       |
1.Introduction likeobjects,suchasChinesetexts,musicalscores,etc.,be-
|           |               |                   |            | cause the                          | numbers of | basic combinations |     | of such    | kind of |
| --------- | ------------- | ----------------- | ---------- | ---------------------------------- | ---------- | ------------------ | --- | ---------- | ------- |
|           |               |                   |            | sequencescanbegreaterthan1million. |            |                    |     | Insummary, | cur-    |
| Recently, | the community | has seen a strong | revival of |                                    |            |                    |     |            |         |
neural networks, which is mainly stimulated by the great rent systems based on DCNN can not be directly used for
success of deep neural network models, specifically Deep image-basedsequencerecognition.
ConvolutionalNeuralNetworks(DCNN),invariousvision Recurrent neural networks (RNN) models, another im-
tasks.However,majorityoftherecentworksrelatedtodeep portant branch of the deep neural networks family, were
neuralnetworkshavedevotedtodetectionorclassification mainly designed for handling sequences. One of the ad-
of object categories [12, 25]. In this paper, we are con- vantages of RNN is that it does not need the position of
cerned with a classic problem in computer vision: image- each element in a sequence object image in both training
based sequence recognition. In real world, a stable of vi- and testing. However, a preprocessing step that converts
1

aninputobjectimageintoasequenceofimagefeatures,is scriptionlayeratthetopofCRNNisadoptedtotranslatethe
usuallyessential. Forexample,Gravesetal. [16]extracta per-framepredictionsbytherecurrentlayersintoalabelse-
setofgeometricalorimagefeaturesfromhandwrittentexts, quence. Though CRNN is composed of different kinds of
while Su and Lu [33] convert word images into sequential networkarchitectures(eg.CNNandRNN),itcanbejointly
HOG features. The preprocessing step is independent of trainedwithonelossfunction.
thesubsequentcomponentsinthepipeline,thustheexisting
Predicted
| systemsbasedonRNNcannotbetrainedandoptimizedin |     |     |     |     |     |     |     |     |     |     |     | "state" |     |     |     |
| ---------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- | --- | --- |
sequence
Transcription
anend-to-endfashion.
|     |     |     |     |     |     |     |     |     |     | Layer |     |     |     | Per-frame |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | --- | --------- | --- |
Severalconventionalscenetextrecognitionmethodsthat - s - t -aa t t e
predictions
| are not | based | on neural | networks |     | also brought |     | insightful |     |     |     |     |     |     |     |     |
| ------- | ----- | --------- | -------- | --- | ------------ | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
(disbritutions)
| ideasandnovelrepresentationsintothisfield. |     |     |     |     |     | Forexample, |     |     |     |     |     | ... |     |     |     |
| ------------------------------------------ | --- | --- | --- | --- | --- | ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Almaza`n et al. [5] and Rodriguez-Serrano et al. [30] pro- ...... Deep
bidirectional
| posedtoembedwordimagesandtextstringsinacommon |     |     |     |     |     |     |     |     |     |     |     | ... |     |     |     |
| --------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
LSTM
| vectorial | subspace, | and | word | recognition |     | is converted | into |     | Recurrent |     |     |     |     |     |     |
| --------- | --------- | --- | ---- | ----------- | --- | ------------ | ---- | --- | --------- | --- | --- | --- | --- | --- | --- |
......
| a retrieval                                   | problem. |     | Yao et | al. [36] | and | Gordo | et al. [14] |     |     | Layers |     |     |     |     |     |
| --------------------------------------------- | -------- | --- | ------ | -------- | --- | ----- | ----------- | --- | --- | ------ | --- | --- | --- | --- | --- |
| usedmid-levelfeaturesforscenetextrecognition. |          |     |        |          |     |       | Though      |     |     |        |     |     |     |     |     |
achieved promising performance on standard benchmarks, Feature
...
these methods are generally outperformed by previous al- sequence
| gorithms | based | on neural | networks |     | [8, 22], | as well | as the |     |     |     |     |     |     |     |     |
| -------- | ----- | --------- | -------- | --- | -------- | ------- | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
Convolutional
approachproposedinthispaper.
feature maps
| The      | main contribution |       | of            | this         | paper   | is a novel      | neural     |     |               |        |     | ... |     |     |     |
| -------- | ----------------- | ----- | ------------- | ------------ | ------- | --------------- | ---------- | --- | ------------- | ------ | --- | --- | --- | --- | --- |
| network  | model,            | whose | network       | architecture |         | is specifically |            |     | Convolutional |        |     |     |     |     |     |
| designed | for recognizing   |       | sequence-like |              | objects |                 | in images. |     |               | Layers |     |     |     |     |     |
Convolutional
The proposed neural network model is named as Convo- feature maps
| lutional    | Recurrent | Neural | Network |      | (CRNN),           | since | it is a |     |     |     |     |     |     |     |     |
| ----------- | --------- | ------ | ------- | ---- | ----------------- | ----- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
| combination | of        | DCNN   | and     | RNN. | For sequence-like |       | ob-     |     |     |     |     |     |     |     |     |
jects, CRNN possesses several distinctive advantages over Input image
| conventional                           | neural | network     |     | models:        | 1)  | It can       | be directly |        |        |                  |               |              |                  |           |         |
| -------------------------------------- | ------ | ----------- | --- | -------------- | --- | ------------ | ----------- | ------ | ------ | ---------------- | ------------- | ------------ | ---------------- | --------- | ------- |
|                                        |        |             |     |                |     |              |             | Figure | 1.     | The network      | architecture. |              | The architecture | consists  | of      |
| learnedfromsequencelabels(forinstance, |        |             |     |                |     | words),      | requir-     |        |        |                  |               |              |                  |           |         |
|                                        |        |             |     |                |     |              |             | three  | parts: | 1) convolutional |               | layers,      | which extract    | a feature | se-     |
| ing no detailed                        |        | annotations |     | (for instance, |     | characters); | 2) It       |        |        |                  |               |              |                  |           |         |
|                                        |        |             |     |                |     |              |             | quence | from   | the input        | image;        | 2) recurrent | layers,          | which     | predict |
has the same property of DCNN on learning informative a label distribution for each frame; 3) transcription layer, which
| representations |     | directly | from | image | data, | requiring | neither |     |     |     |     |     |     |     |     |
| --------------- | --- | -------- | ---- | ----- | ----- | --------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
translatestheper-framepredictionsintothefinallabelsequence.
| hand-craft | features | nor | preprocessing |     | steps, | including | bi- |     |     |     |     |     |     |     |     |
| ---------- | -------- | --- | ------------- | --- | ------ | --------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
narization/segmentation,componentlocalization,etc.;3)It
hasthesamepropertyofRNN,beingabletoproducease- 2.1.FeatureSequenceExtraction
| quence | of labels; | 4)  | It is unconstrained |     |     | to the | lengths of |     |     |     |     |     |     |     |     |
| ------ | ---------- | --- | ------------------- | --- | --- | ------ | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
InCRNNmodel,thecomponentofconvolutionallayers
| sequence-like |     | objects, | requiring | only | height | normalization |     |     |     |     |     |     |     |     |     |
| ------------- | --- | -------- | --------- | ---- | ------ | ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
isconstructedbytakingtheconvolutionalandmax-pooling
| inbothtrainingandtestingphases; |     |     |     |     | 5)Itachievesbetteror |     |     |     |     |     |     |     |     |     |     |
| ------------------------------- | --- | --- | --- | --- | -------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
layersfromastandardCNNmodel(fully-connectedlayers
highlycompetitiveperformanceonscenetexts(wordrecog-
|              |     |       |           |     |                |     |           | areremoved). |     | Suchcomponentisusedtoextractasequen- |     |     |     |     |     |
| ------------ | --- | ----- | --------- | --- | -------------- | --- | --------- | ------------ | --- | ------------------------------------ | --- | --- | --- | --- | --- |
| nition) than | the | prior | arts [23, | 8]; | 6) It contains |     | much less |              |     |                                      |     |     |     |     |     |
parameters than a standard DCNN model, consuming less tialfeaturerepresentationfromaninputimage. Beforebe-
|     |     |     |     |     |     |     |     | ing | fed | into the network, |     | all the | images need | to be | scaled |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----------------- | --- | ------- | ----------- | ----- | ------ |
storagespace.
|     |     |     |     |     |     |     |     | to  | the same | height. | Then | a sequence | of  | feature vectors | is  |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | -------- | ------- | ---- | ---------- | --- | --------------- | --- |
2.TheProposedNetworkArchitecture extracted from the feature maps produced by the compo-
|     |     |     |     |     |     |     |     | nent | of  | convolutional | layers, | which | is the | input for | the re- |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | ------------- | ------- | ----- | ------ | --------- | ------- |
ThenetworkarchitectureofCRNN,asshowninFig.1, currentlayers. Specifically,eachfeaturevectorofafeature
consists of three components, including the convolutional sequenceisgeneratedfromlefttorightonthefeaturemaps
layers, the recurrent layers, and a transcription layer, from by column. This means the i-th feature vector is the con-
bottomtotop. catenationofthei-thcolumnsofallthemaps. Thewidthof
At the bottom of CRNN, the convolutional layers auto- eachcolumninoursettingsisfixedtosinglepixel.
maticallyextractafeaturesequencefromeachinputimage. Asthelayersofconvolution,max-pooling,andelement-
On top of the convolutional network, a recurrent network wise activation function operate on local regions, they are
isbuiltformakingpredictionforeachframeofthefeature translationinvariant. Therefore,eachcolumnofthefeature
sequence, outputtedbytheconvolutionallayers. Thetran- maps corresponds to a rectangle region of the original im-

|     |     |     |     |     |     |     | (a) |     |     |     |     | (b) |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
age(termedthereceptivefield),andsuchrectangleregions
| areinthesameordertotheircorrespondingcolumnsonthe |     |     |     |     |     |     |     |     | Output |     |     | ... |     |
| ------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | ------ | --- | --- | --- | --- |
Gate
| featuremapsfromlefttoright. |     |     | AsillustratedinFig.2,each |     |     |     |     |     |     |     |     |     |     |
| --------------------------- | --- | --- | ------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
hnat
| vectorinthefeaturesequenceisassociatedwithareceptive |     |     |     |     |     |     |     |     |     |     |     | ... |     |
| ---------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
...
| field,andcanbeconsideredastheimagedescriptorforthat |     |     |     |     |     | ... |     |     | ... |     |     |     |     |
| --------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
Cell
region.
...
Forget
|     |     | Feature Sequence |     |     |     |     | Gate | hnat | Input |     |     |     |     |
| --- | --- | ---------------- | --- | --- | --- | --- | ---- | ---- | ----- | --- | --- | --- | --- |
|     |     |                  |     |     |     |     |      |      | Gate  |     |     | ... |     |
...
...
|     |     |     |     |     |     | Figure3.(a)ThestructureofabasicLSTMunit. |     |     |     |     |     | AnLSTMcon- |     |
| --- | --- | --- | --- | --- | --- | ---------------------------------------- | --- | --- | --- | --- | --- | ---------- | --- |
sistsofacellmoduleandthreegates,namelytheinputgate,the
|     |     |     |     |     |     | outputgateandtheforgetgate. |                |        |     | (b)Thestructureofdeepbidirec- |         |     |            |
| --- | --- | --- | --- | --- | --- | --------------------------- | -------------- | ------ | --- | ----------------------------- | ------- | --- | ---------- |
|     |     |     |     |     |     | tionalLSTMweuseinourpaper.  |                |        |     | Combiningaforward(leftto      |         |     |            |
|     |     |     |     |     |     | right)                      | and a backward | (right | to  | left) LSTMs                   | results | in  | a bidirec- |
Receptive field
|                            |     |     |                                 |     |     | tional | LSTM. | Stacking | multiple | bidirectional | LSTM | results | in a |
| -------------------------- | --- | --- | ------------------------------- | --- | --- | ------ | ----- | -------- | -------- | ------------- | ---- | ------- | ---- |
| Figure2.Thereceptivefield. |     |     | Eachvectorintheextractedfeature |     |     |        |       |          |          |               |      |         |      |
sequenceisassociatedwithareceptivefieldontheinputimage, deepbidirectionalLSTM.
andcanbeconsideredasthefeaturevectorofthatfield.
Beingrobust,richandtrainable,deepconvolutionalfea- Thirdly, RNN is able to operate on sequences of arbitrary
tures have been widely adopted for different kinds of vi- lengths,traversingfromstartstoends.
sualrecognitiontasks[25,12]. Somepreviousapproaches AtraditionalRNNunithasaself-connectedhiddenlayer
have employed CNN to learn a robust representation for between its input and output layers. Each time it receives
| sequence-like | objects | such | as scene | text [22]. | However, |         | x    |               |     |            |     |          | h       |
| ------------- | ------- | ---- | -------- | ---------- | -------- | ------- | ---- | ------------- | --- | ---------- | --- | -------- | ------- |
|               |         |      |          |            |          | a frame | t in | the sequence, |     | it updates | its | internal | state t |
these approaches usually extract holistic representation of with a non-linear function that takes both current input x
t
the whole image by CNN, then the local deep features are and past state h as its inputs: h = g(x ,h ). Then
|     |     |     |     |     |     |     |     | t−1 |     |     | t   | t t−1 |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----- | --- |
collected for recognizing each component of a sequence- thepredictiony t ismadebasedonh t . Inthisway,pastcon-
like object. Since CNN requires the input images to be texts{x } arecapturedandutilizedforprediction.Tra-
|     |     |     |     |     |     |     | t(cid:48) t(cid:48)<t |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --------------------- | --- | --- | --- | --- | --- | --- |
scaledtoafixedsizeinordertosatisfywithitsfixedinput ditionalRNNunit,however,suffersfromthevanishinggra-
dimension, it is not appropriate for sequence-like objects dient problem [7], which limits the range of context it can
due to their large length variation. In CRNN, we convey store, andaddsburdentothetrainingprocess. Long-Short
deepfeaturesintosequentialrepresentationsinordertobe TermMemory[18,11](LSTM)isatypeofRNNunitthat
invarianttothelengthvariationofsequence-likeobjects. isspeciallydesignedtoaddressthisproblem.AnLSTM(il-
lustratedinFig.3)consistsofamemorycellandthreemul-
2.2.SequenceLabeling
tiplicativegates,namelytheinput,outputandforgetgates.
Conceptually,thememorycellstoresthepastcontexts,and
| A deep | bidirectional | Recurrent | Neural | Network | is built |     |     |     |     |     |     |     |     |
| ------ | ------------- | --------- | ------ | ------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
onthetopoftheconvolutionallayers,astherecurrentlay- the input and output gates allow the cell to store contexts
|            |                         |                |         |              |       | for                              | a long period | of  | time. Meanwhile, |     | the                | memory | in the |
| ---------- | ----------------------- | -------------- | ------- | ------------ | ----- | -------------------------------- | ------------- | --- | ---------------- | --- | ------------------ | ------ | ------ |
| ers. The   | recurrent               | layers predict | a label | distribution | y for |                                  |               |     |                  |     |                    |        |        |
|            |                         |                |         |              | t     | cellcanbeclearedbytheforgetgate. |               |     |                  |     | Thespecialdesignof |        |        |
| eachframex | inthefeaturesequencex=x |                |         | ,...,x       | . The |                                  |               |     |                  |     |                    |        |        |
|            | t                       |                |         | 1            | T     |                                  |               |     |                  |     |                    |        |        |
LSTMallowsittocapturelong-rangedependencies,which
| advantages | of the | recurrent | layers are | three-fold. | Firstly, |     |     |     |     |     |     |     |     |
| ---------- | ------ | --------- | ---------- | ----------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
oftenoccurinimage-basedsequences.
| RNN has | a strong | capability | of capturing | contextual | in- |     |     |     |     |     |     |     |     |
| ------- | -------- | ---------- | ------------ | ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
formation within a sequence. Using contextual cues for LSTM is directional, it only uses past contexts. How-
|     |     |     |     |     |     | ever, | in image-based |     | sequences, | contexts | from | both | direc- |
| --- | --- | --- | --- | --- | --- | ----- | -------------- | --- | ---------- | -------- | ---- | ---- | ------ |
image-basedsequencerecognitionismorestableandhelp-
fulthantreatingeachsymbolindependently. Takingscene tions are useful and complementary to each other. There-
fore,wefollow[17]andcombinetwoLSTMs,oneforward
| text recognition | as  | an example, | wide | characters | may re- |     |     |     |     |     |     |     |     |
| ---------------- | --- | ----------- | ---- | ---------- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
quire several successive frames to fully describe (refer to andonebackward,intoabidirectionalLSTM.Furthermore,
Fig. 2). Besides, some ambiguous characters are easier to multiple bidirectional LSTMs can be stacked, resulting in
|     |     |     |     |     |     | a deep | bidirectional |     | LSTM as | illustrated | in  | Fig. 3.b. | The |
| --- | --- | --- | --- | --- | --- | ------ | ------------- | --- | ------- | ----------- | --- | --------- | --- |
distinguishwhenobservingtheircontexts,e.g.itiseasierto
recognize “il” by contrasting the character heights than by deep structure allows higher level of abstractions than a
recognizing each of them separately. Secondly, RNN can shallowone,andhasachievedsignificantperformanceim-
provementsinthetaskofspeechrecognition[17].
| back-propagateserrordifferentialstoitsinput,i.e. |     |     |     |     | thecon- |     |     |     |     |     |     |     |     |
| ------------------------------------------------ | --- | --- | --- | --- | ------- | --- | --- | --- | --- | --- | --- | --- | --- |
volutional layer, allowing us to jointly train the recurrent In recurrent layers, error differentials are propagated in
layers and the convolutional layers in a unified network. the opposite directions of the arrows shown in Fig. 3.b,

i.e. Back-Propagation Through Time (BPTT). At the bot- of summation items. However, Eq. 1 can be efficiently
tomoftherecurrentlayers,thesequenceofpropagateddif- computedusingtheforward-backwardalgorithmdescribed
| ferentials | are concatenated |     | into | maps, | inverting | the | opera- | in[15]. |     |     |     |     |     |     |
| ---------- | ---------------- | --- | ---- | ----- | --------- | --- | ------ | ------- | --- | --- | --- | --- | --- | --- |
tionofconvertingfeaturemapsintofeaturesequences,and
| fedbacktotheconvolutionallayers. |         |        |        |                    | Inpractice,wecreate |     |        |                                 |     |     |     |     |     |     |
| -------------------------------- | ------- | ------ | ------ | ------------------ | ------------------- | --- | ------ | ------------------------------- | --- | --- | --- | --- | --- | --- |
|                                  |         |        |        |                    |                     |     |        | 2.3.2 Lexicon-freetranscription |     |     |     |     |     |     |
| a custom                         | network | layer, | called | “Map-to-Sequence”, |                     |     | as the |                                 |     |     |     |     |     |     |
bridgebetweenconvolutionallayersandrecurrentlayers. In this mode, the sequence l∗ that has the highest proba-
|     |     |     |     |     |     |     |     | bility as | defined in | Eq. 1 | is taken | as the prediction. |     | Since |
| --- | --- | --- | --- | --- | --- | --- | --- | --------- | ---------- | ----- | -------- | ------------------ | --- | ----- |
2.3.Transcription
|     |     |     |     |     |     |     |     | there exists                          | no tractable | algorithm |     | to precisely | find          | the so- |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------------------------------- | ------------ | --------- | --- | ------------ | ------------- | ------- |
|     |     |     |     |     |     |     |     | lution,weusethestrategyadoptedin[15]. |              |           |     |              | Thesequencel∗ |         |
Transcriptionistheprocessofconvertingtheper-frame
predictions made by RNN into a label sequence. Mathe- is approximately found by l∗ ≈ B(argmax p(π|y)), i.e.
π
|     |     |     |     |     |     |     |     | takingthemostprobablelabelπ |     |     |     | ateachtimestampt,and |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --------------------------- | --- | --- | --- | -------------------- | --- | --- |
matically, transcription is to find the label sequence with t
maptheresultedsequenceontol∗.
| the highest | probability  |       | conditioned |     | on the | per-frame     | pre- |     |     |     |     |     |     |     |
| ----------- | ------------ | ----- | ----------- | --- | ------ | ------------- | ---- | --- | --- | --- | --- | --- | --- | --- |
| dictions.   | In practice, | there | exists      | two | modes  | of transcrip- |      |     |     |     |     |     |     |     |
tion, namely the lexicon-free and lexicon-based transcrip- 2.3.3 Lexicon-basedtranscription
| tions. A | lexicon | is a set | of label | sequences |     | that prediction |     |     |     |     |     |     |     |     |
| -------- | ------- | -------- | -------- | --------- | --- | --------------- | --- | --- | --- | --- | --- | --- | --- | --- |
isconstraintto,e.g. Inlexicon-basedmode,eachtestsampleisassociatedwith
|     |     | aspellcheckingdictionary. |     |     |     | Inlexicon- |     |     |     |     |     |     |     |     |
| --- | --- | ------------------------- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
free mode, predictions are made without any lexicon. In a lexicon D. Basically, the label sequence is recognized
lexicon-basedmode,predictionsaremadebychoosingthe by choosing the sequence in the lexicon that has high-
|     |     |     |     |     |     |     |     | est conditional | probability |     | defined | in Eq. | 1, i.e. | l∗ = |
| --- | --- | --- | --- | --- | --- | --- | --- | --------------- | ----------- | --- | ------- | ------ | ------- | ---- |
labelsequencethathasthehighestprobability.
|     |     |     |     |     |     |     |     | argmax | p(l|y). | However, | for | large lexicons, | e.g. | the |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | ------- | -------- | --- | --------------- | ---- | --- |
l∈D
50k-wordsHunspellspell-checkingdictionary[1],itwould
2.3.1 Probabilityoflabelsequence
|     |     |     |     |     |     |     |     | be very | time-consuming |     | to perform | an exhaustive |     | search |
| --- | --- | --- | --- | --- | --- | --- | --- | ------- | -------------- | --- | ---------- | ------------- | --- | ------ |
We adopt the conditional probability defined in the Con- over the lexicon, i.e. to compute Equation 1 for all se-
nectionist Temporal Classification (CTC) layer proposed quences in the lexicon and choose the one with the high-
by Graves et al. [15]. The probability is defined for la- est probability. To solve thisproblem, weobserve that the
bel sequence l conditioned on the per-frame predictions labelsequencespredictedvialexicon-freetranscription,de-
| y = y ,...,y |     | , anditignoresthepositionwhereeachla- |     |     |     |     |     |     |     |     |     |     |     |     |
| ------------ | --- | ------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1 T scribed in 2.3.2, are often close to the ground-truth under
belinlislocated. Consequently,whenweusethenegative theeditdistancemetric.Thisindicatesthatwecanlimitour
log-likelihoodofthisprobabilityastheobjectivetotrainthe searchtothenearest-neighborcandidatesN (l(cid:48)),whereδis
δ
themaximaleditdistanceandl(cid:48)isthesequencetranscribed
| network, | we only | need | images | and their | corresponding |     | la- |     |     |     |     |     |     |     |
| -------- | ------- | ---- | ------ | --------- | ------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
bel sequences, avoiding the labor of labeling positions of fromyinlexicon-freemode:
individualcharacters.
Theformulationoftheconditionalprobabilityisbriefly l∗ =arg max p(l|y). (2)
described as follows: The input is a sequence y = l∈Nδ(l(cid:48))
| y ,...,y |     | T   |     |     |     |     |     |     |     |     |     |     |     |     |
| -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
1 T where is the sequence length. Here, each ThecandidatesN (l(cid:48))canbefoundefficientlywiththe
| (cid:60)|L(cid:48)| |     |               |              |     |      |         |             |     |     | δ   |     |     |     |     |
| ------------------- | --- | ------------- | ------------ | --- | ---- | ------- | ----------- | --- | --- | --- | --- | --- | --- | --- |
| y ∈                 | is  | a probability | distribution |     | over | the set | L(cid:48) = |     |     |     |     |     |     |     |
t BK-tree data structure [9], which is a metric tree specifi-
| L∪, where                                        | L   | contains | all labels | in  | the task | (e.g. | all En- |                                 |     |          |        |                   |            |      |
| ------------------------------------------------ | --- | -------- | ---------- | --- | -------- | ----- | ------- | ------------------------------- | --- | -------- | ------ | ----------------- | ---------- | ---- |
|                                                  |     |          |            |     |          |       |         | cally adapted                   | to  | discrete | metric | spaces.           | The search | time |
| glishcharacters),aswellasa’blank’labeldenotedby. |     |          |            |     |          |       | A       |                                 |     |          |        |                   |            |      |
|                                                  |     |          |            |     |          |       |         | complexityofBK-treeisO(log|D|), |     |          |        | where|D|isthelex- |            |      |
sequence-to-sequencemappingfunctionBisdefinedonse-
|            |               |          |          |                    |      |          |          | icon size.      | Therefore  | this          | scheme | readily      | extends        | to very |
| ---------- | ------------- | -------- | -------- | ------------------ | ---- | -------- | -------- | --------------- | ---------- | ------------- | ------ | ------------ | -------------- | ------- |
| quence π   | ∈ L(cid:48)T, | where    | T is     | the length.        | B    | maps     | π onto l |                 |            |               |        |              |                |         |
|            |               |          |          |                    |      |          |          | large lexicons. | In         | our approach, |        | a BK-tree    | is constructed |         |
| by firstly | removing      | the      | repeated | labels,            | then | removing | the      |                 |            |               |        |              |                |         |
|            |               |          |          |                    |      |          |          | offline for     | a lexicon. | Then          | we     | perform fast | online         | search  |
| ’blank’s.  | For           | example, | B maps   | “--hh-e-l-ll-oo--” |      |          |          |                 |            |               |        |              |                |         |
withthetree,byfindingsequencesthathavelessorequalto
| (’-’ represents |     | ’blank’) | onto | “hello”. | Then, | the | condi- |     |     |     |     |     |     |     |
| --------------- | --- | -------- | ---- | -------- | ----- | --- | ------ | --- | --- | --- | --- | --- | --- | --- |
δeditdistancetothequerysequence.
| tional probability |     | is defined | as  | the sum | of probabilities |     | of  |     |     |     |     |     |     |     |
| ------------------ | --- | ---------- | --- | ------- | ---------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
allπthataremappedbyBontol:
2.4.NetworkTraining
|     |     |         | (cid:88) |         |     |     |     | DenotethetrainingdatasetbyX |     |                                |     | ={I ,l | } ,whereI | is  |
| --- | --- | ------- | -------- | ------- | --- | --- | --- | --------------------------- | --- | ------------------------------ | --- | ------ | --------- | --- |
|     |     | p(l|y)= |          | p(π|y), |     |     | (1) |                             |     |                                |     | i      | i i       | i   |
|     |     |         |          |         |     |     |     | thetrainingimageandl        |     | isthegroundtruthlabelsequence. |     |        |           |     |
|     |     |         | π:B(π)=l |         |     |     |     |                             |     | i                              |     |        |           |     |
Theobjectiveistominimizethenegativelog-likelihoodof
| where the | probability |     | of π | is defined |     | as p(π|y) | =   |     |     |     |     |     |     |     |
| --------- | ----------- | --- | ---- | ---------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
conditionalprobabilityofgroundtruth:
(cid:81)T
| yt     | , yt  | is the probability |     | of having | label | π   | at time |     |     |     |     |     |     |     |
| ------ | ----- | ------------------ | --- | --------- | ----- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
| t =1 π | t π t |                    |     |           |       |     | t       |     |     |     |     |     |     |     |
sta m p t . D i rectly computing Eq. 1 would be c omputa- (cid:88)
|     |     |     |     |     |     |     |     |     | O   | =−  | logp(l | |y ), |     | (3) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ------ | ----- | --- | --- |
i i
| tionally | infeasible | due | to the | exponentially |     | large | number |     |     |     |     |     |     |     |
| -------- | ---------- | --- | ------ | ------------- | --- | ----- | ------ | --- | --- | --- | --- | --- | --- | --- |
Ii,li∈X

|     |     |     |     |     |     |     | Table1.Networkconfigurationsummary. |     |     |     |     | Thefirstrowisthetop |     |     |
| --- | --- | --- | --- | --- | --- | --- | ----------------------------------- | --- | --- | --- | --- | ------------------- | --- | --- |
wherey isthesequenceproducedbytherecurrentandcon-
|                       | i   |     |                                  |     |     |     | layer.‘k’,‘s’and‘p’standforkernelsize,strideandpaddingsize |     |     |     |     |     |     |     |
| --------------------- | --- | --- | -------------------------------- | --- | --- | --- | ---------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- |
| volutionallayersfromI |     |     | .Thisobjectivefunctioncalculates |     |     |     |                                                            |     |     |     |     |     |     |     |
i
respectively
| a cost value    | directly | from       | an image       | and | its ground    | truth |     |                    |      |     |                  |     |     |     |
| --------------- | -------- | ---------- | -------------- | --- | ------------- | ----- | --- | ------------------ | ---- | --- | ---------------- | --- | --- | --- |
|                 |          |            |                |     |               |       |     |                    | Type |     | Configurations   |     |     |     |
| label sequence. |          | Therefore, | the network    | can | be end-to-end |       |     |                    |      |     |                  |     |     |     |
|                 |          |            |                |     |               |       |     | Transcription      |      |     |                  | -   |     |     |
| trained         | on pairs | of images  | and sequences, |     | eliminating   | the   |     |                    |      |     |                  |     |     |     |
|                 |          |            |                |     |               |       |     | Bidirectional-LSTM |      |     | #hiddenunits:256 |     |     |     |
procedure of manually labeling all individual components Bidirectional-LSTM #hiddenunits:256
| intrainingimages. |            |         |                 |          |     |         |     | Map-to-Sequence |             |                         |                | -   |     |     |
| ----------------- | ---------- | ------- | --------------- | -------- | --- | ------- | --- | --------------- | ----------- | ----------------------- | -------------- | --- | --- | --- |
|                   |            |         |                 |          |     |         |     |                 | Convolution | #maps:512,k:2×2,s:1,p:0 |                |     |     |     |
| The               | network is | trained | with stochastic | gradient |     | descent |     |                 |             |                         |                |     |     |     |
|                   |            |         |                 |          |     |         |     |                 | MaxPooling  |                         | Window:1×2,s:2 |     |     |     |
(SGD).Gradientsarecalculatedbytheback-propagational-
|          |                |     |                   |     |              |      |     | BatchNormalization |             |                         |     | -   |     |     |
| -------- | -------------- | --- | ----------------- | --- | ------------ | ---- | --- | ------------------ | ----------- | ----------------------- | --- | --- | --- | --- |
| gorithm. | In particular, | in  | the transcription |     | layer, error | dif- |     |                    |             |                         |     |     |     |     |
|          |                |     |                   |     |              |      |     |                    | Convolution | #maps:512,k:3×3,s:1,p:1 |     |     |     |     |
ferentials are back-propagated with the forward-backward BatchNormalization -
algorithm,asdescribedin[15]. Intherecurrentlayers,the Convolution #maps:512,k:3×3,s:1,p:1
|     |     |     |     |     |     |     |     |     | MaxPooling |     | Window:1×2,s:2 |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ---------- | --- | -------------- | --- | --- | --- |
Back-PropagationThroughTime(BPTT)isappliedtocal-
|     |     |     |     |     |     |     |     |     | Convolution | #maps:256,k:3×3,s:1,p:1 |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | ----------- | ----------------------- | --- | --- | --- | --- |
culatetheerrordifferentials.
|                   |     |     |                  |     |      |        |     |     | Convolution | #maps:256,k:3×3,s:1,p:1 |                |     |     |     |
| ----------------- | --- | --- | ---------------- | --- | ---- | ------ | --- | --- | ----------- | ----------------------- | -------------- | --- | --- | --- |
| For optimization, |     | we  | use the ADADELTA |     | [37] | to au- |     |     |             |                         |                |     |     |     |
|                   |     |     |                  |     |      |        |     |     | MaxPooling  |                         | Window:2×2,s:2 |     |     |     |
tomatically calculate per-dimension learning rates. Com- Convolution #maps:128,k:3×3,s:1,p:1
pared with the conventional momentum [31] method, MaxPooling Window:2×2,s:2
ADADELTA requires no manual setting of a learning Convolution #maps:64,k:3×3,s:1,p:1
|            |              |     |         |                   |     |       |     |     | Input | W   | ×32gray-scaleimage |     |     |     |
| ---------- | ------------ | --- | ------- | ----------------- | --- | ----- | --- | --- | ----- | --- | ------------------ | --- | --- | --- |
| rate. More | importantly, |     | we find | that optimization |     | using |     |     |       |     |                    |     |     |     |
ADADELTAconvergesfasterthanthemomentummethod.
860croppedtextimages.Eachtestimageisassociatedwith
| 3.Experiments |     |               |     |              |     |      | a50-wordslexiconwhichisdefinedbyWangetal. |                                              |             |           |     |               |     |         |
| ------------- | --- | ------------- | --- | ------------ | --- | ---- | ----------------------------------------- | -------------------------------------------- | ----------- | --------- | --- | ------------- | --- | ------- |
|               |     |               |     |              |     |      |                                           |                                              |             |           |     |               |     | [34]. A |
|               |     |               |     |              |     |      | full lexicon                              |                                              | is built by | combining | all | the per-image |     | lexi-   |
| To evaluate   | the | effectiveness | of  | the proposed |     | CRNN |                                           |                                              |             |           |     |               |     |         |
|               |     |               |     |              |     |      | cons.                                     | Inaddition,weusea50kwordslexiconconsistingof |             |           |     |               |     |         |
model,weconductedexperimentsonstandardbenchmarks
for scene text recognition and musical score recognition, thewordsintheHunspellspell-checkingdictionary[1].
IC13[24]testdatasetinheritsmostofitsdatafromIC03.
| which are | both challenging |     | vision | tasks. The | datasets | and |     |     |     |     |     |     |     |     |
| --------- | ---------------- | --- | ------ | ---------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
settingfortrainingandtestingaregiveninSec.3.1,thede- Itcontains1,015groundtruthscroppedwordimages.
|                 |     |      |           |             |             |     | IIIT5k    | [28] | contains      | 3,000 | cropped    | word | test | images  |
| --------------- | --- | ---- | --------- | ----------- | ----------- | --- | --------- | ---- | ------------- | ----- | ---------- | ---- | ---- | ------- |
| tailed settings | of  | CRNN | for scene | text images | is provided |     |           |      |               |       |            |      |      |         |
|                 |     |      |           |             |             |     | collected | from | the Internet. |       | Each image | has  | been | associ- |
inSec.3.2,andtheresultswiththecomprehensivecompar-
isons are reported in Sec. 3.3. To further demonstrate the atedtoa50-wordslexiconanda1k-wordslexicon.
SVT[34]testdatasetconsistsof249streetviewimages
generalityofCRNN,weverifytheproposedalgorithmona
musicscorerecognitiontaskinSec.3.4. collected from Google Street View. From them 647 word
|              |     |     |     |     |     |     | imagesarecropped.     |     | Eachwordimagehasa50wordslexi- |       |     |     |     |     |
| ------------ | --- | --- | --- | --- | --- | --- | --------------------- | --- | ----------------------------- | ----- | --- | --- | --- | --- |
| 3.1.Datasets |     |     |     |     |     |     | condefinedbyWangetal. |     |                               | [34]. |     |     |     |     |
For all the experiments for scene text recognition, we 3.2.ImplementationDetails
| use the | synthetic | dataset | (Synth) released |     | by Jaderberg | et  |     |     |     |     |     |     |     |     |
| ------- | --------- | ------- | ---------------- | --- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- |
al. [20]asthetrainingdata. Thedatasetcontains8millions The network configuration we use in our experiments
trainingimagesandtheircorrespondinggroundtruthwords. is summarized in Table 1. The architecture of the con-
Such images are generated by a synthetic text engine and volutional layers is based on the VGG-VeryDeep architec-
|                     |     |                                   |     |     |     |     | tures | [32]. | A tweak is | made | in order | to make | it suitable |     |
| ------------------- | --- | --------------------------------- | --- | --- | --- | --- | ----- | ----- | ---------- | ---- | -------- | ------- | ----------- | --- |
| arehighlyrealistic. |     | Ournetworkistrainedonthesynthetic |     |     |     |     |       |       |            |      |          |         |             |     |
data once, and tested on all other real-world test datasets for recognizing English texts. In the 3rd and the 4th max-
withoutanyfine-tuningontheirtrainingdata. Eventhough pooling layers, we adopt 1 × 2 sized rectangular pooling
theCRNNmodelispurelytrainedwithsynthetictextdata, windows instead of the conventional squared ones. This
itworkswellonrealimagesfromstandardtextrecognition tweak yields feature maps with larger width, hence longer
|     |     |     |     |     |     |     | feature | sequence. | For | example, | an  | image | containing | 10  |
| --- | --- | --- | --- | --- | --- | --- | ------- | --------- | --- | -------- | --- | ----- | ---------- | --- |
benchmarks.
Fourpopularbenchmarksforscenetextrecognitionare charactersistypicallyofsize100×32,fromwhichafeature
used for performance evaluation, namely ICDAR 2003 sequence25framescanbegenerated. Thislengthexceeds
(IC03), ICDAR 2013 (IC13), IIIT 5k-word (IIIT5k), and thelengthsofmostEnglishwords. Ontopofthat,therect-
StreetViewText(SVT). angularpoolingwindowsyieldrectangularreceptivefields
IC03[27]testdatasetcontains251sceneimageswithla- (illustrated in Fig. 2), which are beneficial for recognizing
beledtextboundingboxes. FollowingWangetal. [34],we somecharactersthathavenarrowshapes,suchas’i’and’l’.
ignoreimagesthateithercontainnon-alphanumericcharac- Thenetworknotonlyhasdeepconvolutionallayers,but
tersorhavelessthanthreecharacters,andgetatestsetwith also has recurrent layers. Both are known to be hard to

Table3.Comparisonamongvariousmethods.Attributesforcom-
| train. We                                       | find | that the | batch | normalization |     | [19] technique |     |                     |          |            |              |         |            |
| ----------------------------------------------- | ---- | -------- | ----- | ------------- | --- | -------------- | --- | ------------------- | -------- | ---------- | ------------ | ------- | ---------- |
|                                                 |      |          |       |               |     |                |     | parison include:    | 1) being | end-to-end | trainable    | (E2E    | Train); 2) |
| isextremelyusefulfortrainingnetworkofsuchdepth. |      |          |       |               |     |                | Two |                     |          |            |              |         |            |
|                                                 |      |          |       |               |     |                |     | using convolutional | features | that       | are directly | learned | from im-   |
batchnormalizationlayersareinsertedafterthe5thand6th
|               |        |               |     |      |     |       |         | ages rather | than using hand-crafted |     | ones | (Conv Ftrs); | 3) requir- |
| ------------- | ------ | ------------- | --- | ---- | --- | ----- | ------- | ----------- | ----------------------- | --- | ---- | ------------ | ---------- |
| convolutional | layers | respectively. |     | With | the | batch | normal- |             |                         |     |      |              |            |
ingnogroundtruthboundingboxesforcharactersduringtraining
izationlayers,thetrainingprocessisgreatlyaccelerated.
|     |     |     |     |     |     |     |     | (CharGT-Free); | 4) not confined | to  | a pre-defined |     | dictionary (Un- |
| --- | --- | --- | --- | --- | --- | --- | --- | -------------- | --------------- | --- | ------------- | --- | --------------- |
WeimplementthenetworkwithintheTorch7[10]frame- constrained); 5)themodelsize(ifanend-to-endtrainablemodel
work,withcustomimplementationsfortheLSTMunits(in
|     |     |     |     |     |     |     |     | is used), | measured by the | number | of model | parameters | (Model |
| --- | --- | --- | --- | --- | --- | --- | --- | --------- | --------------- | ------ | -------- | ---------- | ------ |
Torch7/CUDA), the transcription layer (in C++) and the Size,Mstandsformillions).
BK-tree data structure (in C++). Experiments are carried deniartsnocnU
eerF-TGrahC
eziSledoM
outonaworkstationwitha2.50GHzIntel(R)Xeon(R)E5- niarTE2E srtFvnoC
2609CPU,64GBRAMandanNVIDIA(R)Tesla(TM)K40
| GPU. Networks |     | are trained |     | with ADADELTA, |     | setting | the |     |     |     |     |     |     |
| ------------- | --- | ----------- | --- | -------------- | --- | ------- | --- | --- | --- | --- | --- | --- | --- |
parameter ρ to 0.9. During training, all images are scaled Wangetal.[34] (cid:55) (cid:55) (cid:55) (cid:52) -
to100×32inordertoacceleratethetrainingprocess. The (cid:55) (cid:55) (cid:55) (cid:55)
|     |     |     |     |     |     |     |     | Mishraetal.[28] |     |     |     |     | -   |
| --- | --- | --- | --- | --- | --- | --- | --- | --------------- | --- | --- | --- | --- | --- |
trainingprocesstakesabout50hourstoreachconvergence.
|     |     |     |     |     |     |     |     | Wangetal.[35] |     |     | (cid:55) (cid:52) | (cid:55) (cid:52) | -   |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------- | --- | --- | ----------------- | ----------------- | --- |
Testing images are scaled to have height 32. Widths are Goeletal.[13] (cid:55) (cid:55) (cid:52) (cid:55) -
proportionally scaled with heights, but at least 100 pixels. (cid:55) (cid:55) (cid:55) (cid:52)
|     |     |     |     |     |     |     |     | Bissaccoetal.[8] |     |     |     |     | -   |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------------- | --- | --- | --- | --- | --- |
The average testing time is 0.16s/sample, as measured on AlsharifandPineau[6] (cid:55) (cid:52) (cid:55) (cid:52) -
IC03withoutalexicon. Theapproximatelexiconsearchis Almaza´netal.[5] (cid:55) (cid:55) (cid:52) (cid:55) -
appliedtothe50klexiconofIC03,withtheparameterδset Yaoetal.[36] (cid:55) (cid:55) (cid:55) (cid:52)
-
|     |     |     |     |     |     |     |     |     |     |     | (cid:55) (cid:55) | (cid:52) | (cid:55) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----------------- | -------- | -------- |
to3. Testingeachsampletakes0.53sonaverage. Rodrguez-Serranoetal.[30] -
|     |     |     |     |     |     |     |     | Jaderbergetal.[23] |     |     | (cid:55) (cid:52) | (cid:55) (cid:52) | -   |
| --- | --- | --- | --- | --- | --- | --- | --- | ------------------ | --- | --- | ----------------- | ----------------- | --- |
3.3.ComparativeEvaluation SuandLu[33] (cid:55) (cid:55) (cid:52) (cid:52) -
|           |             |     |              |     |           |       |         |                    |     |     | (cid:55) (cid:55) | (cid:55)          | (cid:55)      |
| --------- | ----------- | --- | ------------ | --- | --------- | ----- | ------- | ------------------ | --- | --- | ----------------- | ----------------- | ------------- |
|           |             |     |              |     |           |       |         | Gordo[14]          |     |     |                   |                   | -             |
| All the   | recognition |     | accuracies   | on  | the above | four  | public  |                    |     |     |                   |                   |               |
|           |             |     |              |     |           |       |         | Jaderbergetal.[22] |     |     | (cid:52) (cid:52) | (cid:52)          | (cid:55) 490M |
| datasets, | obtained    | by  | the proposed |     | CRNN      | model | and the |                    |     |     |                   |                   |               |
|           |             |     |              |     |           |       |         | Jaderbergetal.[21] |     |     | (cid:52) (cid:52) | (cid:52) (cid:52) | 304M          |
recentstate-of-the-artstechniquesincludingtheapproaches
|     |     |     |     |     |     |     |     | CRNN |     |     | (cid:52) (cid:52) | (cid:52) (cid:52) | 8.3M |
| --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | ----------------- | ----------------- | ---- |
basedondeepmodels[23,22,21],areshowninTable2.
Intheconstrainedlexiconcases,ourmethodconsistently
outperformsmoststate-of-the-artsapproaches,andinaver-
casearestillpromising.
| agebeatsthebesttextreaderproposedin[22]. |          |             |     |     |         | Specifically, |      |             |               |     |                |     |             |
| ---------------------------------------- | -------- | ----------- | --- | --- | ------- | ------------- | ---- | ----------- | ------------- | --- | -------------- | --- | ----------- |
|                                          |          |             |     |     |         |               |      | For further | understanding |     | the advantages |     | of the pro- |
| we obtain                                | superior | performance |     | on  | IIIT5k, | and SVT       | com- |             |               |     |                |     |             |
posedalgorithmoverothertextrecognitionapproaches,we
| pared to | [22], | only achieved |     | lower | performance |     | on IC03 |     |     |     |     |     |     |
| -------- | ----- | ------------- | --- | ----- | ----------- | --- | ------- | --- | --- | --- | --- | --- | --- |
provideacomprehensivecomparisononseveralproperties
| with the | “Full” | lexicon. | Note | that | the model |     | in[22] is |     |     |     |     |     |     |
| -------- | ------ | -------- | ---- | ---- | --------- | --- | --------- | --- | --- | --- | --- | --- | --- |
namedE2ETrain,ConvFtrs,CharGT-Free,Unconstrained,
| trained on | a specific | dictionary, |     | namely | that | each | word is |     |     |     |     |     |     |
| ---------- | ---------- | ----------- | --- | ------ | ---- | ---- | ------- | --- | --- | --- | --- | --- | --- |
andModelSize,assummarizedinTable3.
| associated | to a | class label. | Unlike | [22], | CRNN | is  | not lim- |     |                    |     |         |         |           |
| ---------- | ---- | ------------ | ------ | ----- | ---- | --- | -------- | --- | ------------------ | --- | ------- | ------- | --------- |
|            |      |              |        |       |      |     |          | E2E | Train: This column | is  | to show | whether | a certain |
itedtorecognizeawordinaknowndictionary,andableto
textreadingmodelisend-to-endtrainable,withoutanypre-
| handlerandomstrings(e.g. |     |     |     | telephonenumbers),sentences |     |     |     |     |     |     |     |     |     |
| ------------------------ | --- | --- | --- | --------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
processorthroughseveralseparatedsteps,whichindicates
| or other | scripts | like Chinese |     | words. | Therefore, | the | results |                                              |     |     |     |     |       |
| -------- | ------- | ------------ | --- | ------ | ---------- | --- | ------- | -------------------------------------------- | --- | --- | --- | --- | ----- |
|          |         |              |     |        |            |     |         | suchapproachesareelegantandcleanfortraining. |     |     |     |     | Ascan |
ofCRNNarecompetitiveonallthetestingdatasets.
|     |     |     |     |     |     |     |     | be observed | from Table | 3, only | the models | based | on deep |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------- | ---------- | ------- | ---------- | ----- | ------- |
Intheunconstrainedlexiconcases,ourmethodachieves
|                              |     |     |     |                      |     |     |     | neural networks | including | [22, | 21] as | well as | CRNN have |
| ---------------------------- | --- | --- | --- | -------------------- | --- | --- | --- | --------------- | --------- | ---- | ------ | ------- | --------- |
| thebestperformanceonSVT,yet, |     |     |     | isstillbehindsomeap- |     |     |     |                 |           |      |        |         |           |
thisproperty.
| proaches      | [8, 22] | on IC03 | and | IC13.   | Note   | that the | blanks   |      |                   |     |             |         |        |
| ------------- | ------- | ------- | --- | ------- | ------ | -------- | -------- | ---- | ----------------- | --- | ----------- | ------- | ------ |
|               |         |         |     |         |        |          |          | Conv | Ftrs: This column | is  | to indicate | whether | an ap- |
| in the “none” |         | columns | of  | Table 2 | denote | that     | such ap- |      |                   |     |             |         |        |
proachusestheconvolutionalfeatureslearnedfromtraining
| proaches | are unable | to  | be applied |     | to recognition |     | without |     |     |     |     |     |     |
| -------- | ---------- | --- | ---------- | --- | -------------- | --- | ------- | --- | --- | --- | --- | --- | --- |
imagesdirectlyorhandcraftfeaturesasthebasicrepresen-
| lexicon or | did | not report | the | recognition | accuracies |     | in the |     |     |     |     |     |     |
| ---------- | --- | ---------- | --- | ----------- | ---------- | --- | ------ | --- | --- | --- | --- | --- | --- |
tations.
| unconstrained |     | cases. | Our method | uses | only | synthetic | text |     |     |     |     |     |     |
| ------------- | --- | ------ | ---------- | ---- | ---- | --------- | ---- | --- | --- | --- | --- | --- | --- |
withwordlevellabelsasthetrainingdata,verydifferentto CharGT-Free: This column is to indicate whether the
|     |     |     |     |     |     |     |     | character-level | annotations | are | essential | for | training the |
| --- | --- | --- | --- | --- | --- | --- | --- | --------------- | ----------- | --- | --------- | --- | ------------ |
PhotoOCR[8]whichused7.9millionsofrealwordimages
withcharacter-levelannotationsfortraining. Thebestper- model. As the input and output labels of CRNN can be a
formance is reported by [22] in the unconstrained lexicon sequence,character-levelannotationsarenotnecessary.
cases,benefitingfromitslargedictionary,however,itisnot Unconstrained: Thiscolumnistoindicatewhetherthe
amodelstrictlyunconstrainedtoalexiconasmentionedbe- trainedmodelisconstrainedtoaspecificdictionary,unable
fore. Inthissense,ourresultsintheunconstrainedlexicon to handling out-of-dictionary words or random sequences.

Table2.Recognitionaccuracies(%)onfourdatasets.Inthesecondrow,“50”,“1k”,“50k”and“Full”denotethelexiconused,and“None”
denotesrecognitionwithoutalexicon.(*[22]isnotlexicon-freeinthestrictsense,asitsoutputsareconstrainedtoa90kdictionary.
|     |                           |     |     |      | IIIT5k |      |      | SVT  |      |      | IC03 |      | IC13 |
| --- | ------------------------- | --- | --- | ---- | ------ | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- |
|     |                           |     |     |      | 50 1k  | None | 50   | None | 50   | Full | 50k  | None | None |
|     | ABBYY[34]                 |     |     | 24.3 |        | - -  | 35.0 | -    | 56.0 | 55.0 | -    | -    | -    |
|     | Wangetal.[34]             |     |     |      | -      | - -  | 57.0 | -    | 76.0 | 62.0 | -    | -    | -    |
|     | Mishraetal.[28]           |     |     | 64.1 | 57.5   | -    | 73.2 | -    | 81.8 | 67.8 | -    | -    | -    |
|     | Wangetal.[35]             |     |     |      | -      | - -  | 70.0 | -    | 90.0 | 84.0 | -    | -    | -    |
|     | Goeletal.[13]             |     |     |      | -      | - -  | 77.3 | -    | 89.7 | -    | -    | -    | -    |
|     | Bissaccoetal.[8]          |     |     |      | -      | - -  | 90.4 | 78.0 | -    | -    | -    | -    | 87.6 |
|     | AlsharifandPineau[6]      |     |     |      | -      | - -  | 74.3 | -    | 93.1 | 88.6 | 85.1 | -    | -    |
|     | Almaza´netal.[5]          |     |     | 91.2 | 82.1   | -    | 89.2 | -    | -    | -    | -    | -    | -    |
|     | Yaoetal.[36]              |     |     | 80.2 | 69.3   | -    | 75.9 | -    | 88.5 | 80.3 | -    | -    | -    |
|     | Rodrguez-Serranoetal.[30] |     |     | 76.1 | 57.4   | -    | 70.0 | -    | -    | -    | -    | -    | -    |
|     | Jaderbergetal.[23]        |     |     |      | -      | - -  | 86.1 | -    | 96.2 | 91.5 | -    | -    | -    |
|     | SuandLu[33]               |     |     |      | -      | - -  | 83.0 | -    | 92.0 | 82.0 | -    | -    | -    |
|     | Gordo[14]                 |     |     | 93.3 | 86.6   | -    | 91.8 | -    | -    | -    | -    | -    | -    |
Jaderbergetal.[22] 97.1 92.7 - 95.4 80.7* 98.7 98.6 93.3 93.1* 90.8*
Jaderbergetal.[21] 95.5 89.6 - 93.2 71.7 97.8 97.0 93.4 89.6 81.8
|     | CRNN |     |     | 97.6 | 94.4 | 78.2 | 96.4 | 80.8 | 98.7 | 97.6 | 95.5 | 89.4 | 86.7 |
| --- | ---- | --- | --- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- | ---- |
IC03 (50k lexicon)
| Notice | that | though the recent | models | learned | by  | label em- |     |     |     |     |     |     |     |
| ------ | ---- | ----------------- | ------ | ------- | --- | --------- | --- | --- | --- | --- | --- | --- | --- |
0.98
| bedding | [5, | 14] and incremental |     | learning | [22] | achieved |     |     |     |     |     |     |     |
| ------- | --- | ------------------- | --- | -------- | ---- | -------- | --- | --- | --- | --- | --- | --- | --- |
highly competitive performance, they are constrained to a 0.96 95.5% 95.7% 95.9%
95.4%
specificdictionary.
ycaruccA noitingoceR
| Model                                                | Size:   |             |       |            |             |         |     |     | 0.94 | 93.7% |     |     | 2420ms |
| ---------------------------------------------------- | ------- | ----------- | ----- | ---------- | ----------- | ------- | --- | --- | ---- | ----- | --- | --- | ------ |
|                                                      |         | This column | is    | to report  | the storage | space   |     |     |      |       |     |     |        |
| of the                                               | learned | model. In   | CRNN, | all layers | have        | weight- |     |     | 0.92 |       |     |     |        |
| sharingconnections,andthefully-connectedlayersarenot |         |             |       |            |             |         |     |     |      |       |     |     | 1220ms |
0.90
needed. Consequently,thenumberofparametersofCRNN
89.4%
ismuchlessthanthemodelslearnedonthevariantsofCNN
0.88
[22,21],resultinginamuchsmallermodelcomparedwith
370ms
| [22,21].Ourmodelhas8.3millionparameters,takingonly |     |     |     |     |     |     |     |     | 0.86 |      | 90ms |     |     |
| -------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | ---- | ---- | --- | --- |
|                                                    |     |     |     |     |     |     |     |     | <1ms | 12ms |      |     |     |
33MB RAM (using 4-bytes single-precision float for each 0 1 2 3 4 5
Value ofδ
parameter),thusitcanbeeasilyportedtomobiledevices. Figure4.Bluelinegraph: recognitionaccuracyasafunctionpa-
Table3clearlyshowsthedifferencesamongdifferentap- rameterδ. Redbars: lexiconsearchtimepersample. Testedon
| proaches | in  | details, and fully | demonstrates |     | the | advantages |     |     |     |     |     |     |     |
| -------- | --- | ------------------ | ------------ | --- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- |
theIC03datasetwiththe50klexicon.
ofCRNNoverothercompetingmethods.
Inaddition,totesttheimpactofparameterδ,weexper-
iment different values of δ in Eq. 2. In Fig. 4 we plot the and individual notes recognition [29]. We cast the OMR
recognition accuracy as a function of δ. Larger δ results asasequencerecognitionproblem,andpredictasequence
inmorecandidates,thusmoreaccuratelexicon-basedtran- of musical notes directly from the image with CRNN. For
scription. Ontheotherhand,thecomputationalcostgrows simplicity,werecognizepitchesonly,ignoreallchordsand
withlargerδ,duetolongerBK-treesearchtime,aswellas assumethesamemajorscales(Cmajor)forallscores.
larger number of candidate sequences for testing. In prac- To the best of our knowledge, there exists no public
| tice, we | choose | δ = 3 as | a tradeoff | between | accuracy | and |     |     |     |     |     |     |     |
| -------- | ------ | -------- | ---------- | ------- | -------- | --- | --- | --- | --- | --- | --- | --- | --- |
datasetsforevaluatingalgorithmsonpitchrecognition. To
speed.
preparethetrainingdataneededbyCRNN,wecollect2650
|     |     |     |     |     |     |     | imagesfrom[2]. |     |     | Eachimagecontainsafragmentofscore |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | -------------- | --- | --- | --------------------------------- | --- | --- | --- |
3.4.MusicalScoreRecognition
|     |     |     |     |     |     |     | containing |     | 3 to | 20 notes. | We  | manually | label the ground |
| --- | --- | --- | --- | --- | --- | --- | ---------- | --- | ---- | --------- | --- | -------- | ---------------- |
A musical score typically consists of sequences of mu- truth label sequences (sequences of not ezpitches) for all
sical notes arranged on staff lines. Recognizing musical the images. The collected images are augmented to 265k
scores in images is known as the Optical Music Recogni- trainingsamplesbybeingrotated,scaledandcorruptedwith
tion(OMR)problem. Previousmethodsoftenrequiresim- noise,andbyreplacingtheirbackgroundswithnaturalim-
agepreprocessing(mostlybinirization),stafflinesdetection ages. For testing, we create three datasets: 1) “Clean”,

which contains 260 images collected from [2]. Examples Tab. 4 summarizes the results. The CRNN outper-
are shown in Fig. 5.a; 2) “Synthesized”, which is created formsthetwocommercialsystemsbyalargemargin. The
from “Clean”, using the augmentation strategy mentioned Capella Scan and PhotoScore systems perform reasonably
above. It contains 200 samples, some of which are shown wellontheCleandataset,buttheirperformancesdropsig-
in Fig. 5.b; 3) “Real-World”, which contains 200 images nificantly on synthesized and real-world data. The main
of score fragments taken from music books with a phone reasonisthattheyrelyonrobustbinarizationtodetectstaff
camera. ExamplesareshowninFig.5.c.1 linesandnotes,butthebinarizationstepoftenfailsonsyn-
thesizedandreal-worlddataduetobadlightingcondition,
|     |     |     |     |     |     |     | noisecorruptionandclutteredbackground. |       |                    |     |                           | TheCRNN,on |            |
| --- | --- | --- | --- | --- | --- | --- | -------------------------------------- | ----- | ------------------ | --- | ------------------------- | ---------- | ---------- |
|     |     |     |     |     |     |     | the other                              | hand, | uses convolutional |     | features                  | that       | are highly |
|     |     |     |     |     |     |     | robusttonoisesanddistortions.          |       |                    |     | Besides,recurrentlayersin |            |            |
CRNNcanutilizecontextualinformationinthescore.Each
|     |     |     |     |     |     |     | note is | recognized | not only | itself, | but also | by  | the nearby |
| --- | --- | --- | --- | --- | --- | --- | ------- | ---------- | -------- | ------- | -------- | --- | ---------- |
notes.Consequently,somenotescanberecognizedbycom-
|     |     |     |     |     |     |     | paring them | with | the nearby |     | notes, e.g. | contrasting | their |
| --- | --- | --- | --- | --- | --- | --- | ----------- | ---- | ---------- | --- | ----------- | ----------- | ----- |
verticalpositions.
TheresultshaveshownthegeneralityofCRNN,inthat
|     |     |     |     |     |     |     | it can be      | readily   | applied      | to other          | image-based |             | sequence |
| --- | --- | --- | --- | --- | --- | --- | -------------- | --------- | ------------ | ----------------- | ----------- | ----------- | -------- |
|     |     |     |     |     |     |     | recognition    | problems, | requiring    |                   | minimal     | domain      | knowl-   |
|     |     |     |     |     |     |     | edge. Compared |           | with Capella |                   | Scan and    | PhotoScore, | our      |
|     |     |     |     |     |     |     | CRNN-based     | system    | is           | still preliminary |             | and misses  | many     |
functionalities.ButitprovidesanewschemeforOMR,and
hasshownpromisingcapabilitiesinpitchrecognition.
4.Conclusion
Figure5.(a)Cleanmusicalscoresimagescollectedfrom[2](b)
| Synthesized | musical | score | images. (c) | Real-world |     | score images |     |     |     |     |     |     |     |
| ----------- | ------- | ----- | ----------- | ---------- | --- | ------------ | --- | --- | --- | --- | --- | --- | --- |
takenwithamobilephonecamera. In this paper, we have presented a novel neural net-
|     |     |     |     |     |     |     | work architecture, |     | called | Convolutional |     | Recurrent | Neural |
| --- | --- | --- | --- | --- | --- | --- | ------------------ | --- | ------ | ------------- | --- | --------- | ------ |
Since we have limited training data, we use a simpli- Network(CRNN),whichintegratestheadvantagesofboth
fied CRNN configuration in order to reduce model capac- ConvolutionalNeuralNetworks(CNN)andRecurrentNeu-
ralNetworks(RNN).CRNNisabletotakeinputimagesof
| ity. Different | from | the | configuration | specified |     | in Tab. 1, |     |     |     |     |     |     |     |
| -------------- | ---- | --- | ------------- | --------- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- |
the 4th and 6th convolution layers are removed, and the varyingdimensionsandproducespredictionswithdifferent
2-layer bidirectional LSTM is replaced by a 2-layer sin- lengths. Itdirectlyrunsoncoarselevellabels(e.g. words),
gle directional LSTM. The network is trained on the pairs requiring no detailed annotations for each individual ele-
of images and corresponding label sequences. Two mea- ment (e.g. characters) in the training phase. Moreover,
asCRNNabandonsfullyconnectedlayersusedinconven-
| sures are used | for | evaluating | the recognition |     | performance: |     |     |     |     |     |     |     |     |
| -------------- | --- | ---------- | --------------- | --- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- |
1)fragmentaccuracy,i.e.thepercentageofscorefragments tional neural networks, it results in a much more compact
correctly recognized; 2) average edit distance, i.e. the av- and efficient model. All these properties make CRNN an
excellentapproachforimage-basedsequencerecognition.
| erage edit | distance | between | predicted | pitch | sequences | and |     |     |     |     |     |     |     |
| ---------- | -------- | ------- | --------- | ----- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
the ground truths. For comparison, we evaluate two com- The experiments on the scene text recognition bench-
mercialOMRengines,namelytheCapellaScan[3]andthe marksdemonstratethatCRNNachievessuperiororhighly
PhotoScore[4]. competitive performance, compared with conventional
methodsaswellasotherCNNandRNNbasedalgorithms.
| Table 4. Comparison |     | of pitch | recognition |     | accuracies, | among |                                                  |     |     |     |     |     |     |
| ------------------- | --- | -------- | ----------- | --- | ----------- | ----- | ------------------------------------------------ | --- | --- | --- | --- | --- | --- |
|                     |     |          |             |     |             |       | Thisconfirmstheadvantagesoftheproposedalgorithm. |     |     |     |     |     | In  |
CRNNandtwocommercialOMRsystems,onthethreedatasets addition, CRNN significantly outperforms other competi-
| wehavecollected. |     | Performancesareevaluatedbyfragmentaccu- |     |     |     |     |     |     |     |     |     |     |     |
| ---------------- | --- | --------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
torsonabenchmarkforOpticalMusicRecognition(OMR),
raciesandaverageeditdistance(“fragmentaccuracy/averageedit
whichverifiesthegeneralityofCRNN.
distance”).
|                |     |            |             |     |            |     | Actually,  | CRNN          | is a          | general | framework,       | thus     | it can be  |
| -------------- | --- | ---------- | ----------- | --- | ---------- | --- | ---------- | ------------- | ------------- | ------- | ---------------- | -------- | ---------- |
|                |     | Clean      | Synthesized |     | Real-World |     |            |               |               |         |                  |          |            |
|                |     |            |             |     |            |     | applied    | to other      | domains       | and     | problems         | (such    | as Chinese |
| CapellaScan[3] |     | 51.9%/1.75 | 20.0%/2.31  |     | 43.5%/3.05 |     |            |               |               |         |                  |          |            |
|                |     |            |             |     |            |     | character  | recognition), | which         |         | involve sequence |          | prediction |
| PhotoScore[4]  |     | 55.0%/2.34 | 28.0%/1.85  |     | 20.4%/3.00 |     |            |               |               |         |                  |          |            |
|                |     |            |             |     |            |     | in images. | To            | further speed | up      | CRNN             | and make | it more    |
| CRNN           |     | 74.6%/0.37 | 81.5%/0.30  |     | 84.0%/0.30 |     |            |               |               |         |                  |          |            |
practicalinreal-worldapplicationsisanotherdirectionthat
1Wewillreleasethedatasetforacademicuse. isworthyofexplorationinthefuture.

Acknowledgement [20] M.Jaderberg,K.Simonyan,A.Vedaldi,andA.Zisserman.
Syntheticdataandartificialneuralnetworksfornaturalscene
ThisworkwasprimarilysupportedbyNationalNatural textrecognition. NIPSDeepLearningWorkshop,2014. 5
| ScienceFoundationofChina(NSFC)(No. |     |     | 61222308). |     |                                                       |     |     |     |     |     |     |     |
| ---------------------------------- | --- | --- | ---------- | --- | ----------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- |
|                                    |     |     |            |     | [21] M.Jaderberg,K.Simonyan,A.Vedaldi,andA.Zisserman. |     |     |     |     |     |     |     |
Deepstructuredoutputlearningforunconstrainedtextrecog-
References
|     |     |     |     |     | nition. | InICLR,2015. |     | 6,7 |     |     |     |     |
| --- | --- | --- | --- | --- | ------- | ------------ | --- | --- | --- | --- | --- | --- |
[1] http://hunspell.sourceforge.net/. 4,5 [22] M.Jaderberg,K.Simonyan,A.Vedaldi,andA.Zisserman.
Readingtextinthewildwithconvolutionalneuralnetworks.
| [2] https://musescore.com/sheetmusic. |     |     | 7,8 |     |                      |     |     |           |     |     |     |     |
| ------------------------------------- | --- | --- | --- | --- | -------------------- | --- | --- | --------- | --- | --- | --- | --- |
|                                       |     |     |     |     | IJCV(Accepted),2015. |     |     | 1,2,3,6,7 |     |     |     |     |
[3] http://www.capella.de/us/index.
|     |     |     |     |     | [23] M.Jaderberg,A.Vedaldi,andA.Zisserman. |     |     |     |     |     | Deepfeatures |     |
| --- | --- | --- | --- | --- | ------------------------------------------ | --- | --- | --- | --- | --- | ------------ | --- |
cfm/products/capella-scan/
InECCV,2014.
| info-capella-scan/. |     | 8   |     |     | fortextspotting. |     |     |     |     | 2,6,7 |     |     |
| ------------------- | --- | --- | --- | --- | ---------------- | --- | --- | --- | --- | ----- | --- | --- |
http://www.sibelius.com/products/ [24] D.Karatzas,F.Shafait,S.Uchida,M.Iwamura,L.G.iBig-
[4]
|                           |                 |               |                 |       | orda,         | S. R.         | Mestre, | J. Mas, | D. F.  | Mota,   | J. Almaza´n, | and |
| ------------------------- | --------------- | ------------- | --------------- | ----- | ------------- | ------------- | ------- | ------- | ------ | ------- | ------------ | --- |
| photoscore/ultimate.html. |                 |               | 8               |       |               |               |         |         |        |         |              |     |
|                           |                 |               |                 |       | L.            | de las Heras. | ICDAR   | 2013    | robust | reading | competition. |     |
| [5] J. Almaza´n,          | A. Gordo,       | A. Forne´s,   | and E. Valveny. | Word  |               |               |         |         |        |         |              |     |
|                           |                 |               |                 |       | InICDAR,2013. |               | 5       |         |        |         |              |     |
| spotting                  | and recognition | with embedded | attributes.     | PAMI, |               |               |         |         |        |         |              |     |
36(12):2552–2566,2014. 2,6,7 [25] A. Krizhevsky, I. Sutskever, and G. E. Hinton. Imagenet
|                            |     |                               |     |     | classification |     | with | deep convolutional |     | neural | networks. | In  |
| -------------------------- | --- | ----------------------------- | --- | --- | -------------- | --- | ---- | ------------------ | --- | ------ | --------- | --- |
| [6] O.AlsharifandJ.Pineau. |     | End-to-endtextrecognitionwith |     |     |                |     |      |                    |     |        |           |     |
|                            |     |                               |     |     | NIPS,2012.     |     | 1,3  |                    |     |        |           |     |
| hybridHMMmaxoutmodels.     |     | ICLR,2014.                    | 6,7 |     |                |     |      |                    |     |        |           |     |
[7] Y. Bengio, P. Y. Simard, and P. Frasconi. Learning long- [26] Y.LeCun, L.Bottou, Y.Bengio, andP.Haffner. Gradient-
term dependencies with gradient descent is difficult. NN, based learning applied to document recognition. Proceed-
|                    |            |           |             |      | ingsoftheIEEE,86(11):2278–2324,1998. |           |               |     |          |     | 1        |       |
| ------------------ | ---------- | --------- | ----------- | ---- | ------------------------------------ | --------- | ------------- | --- | -------- | --- | -------- | ----- |
| 5(2):157–166,1994. |            | 3         |             |      |                                      |           |               |     |          |     |          |       |
|                    |            |           |             |      | [27] S.                              | M. Lucas, | A. Panaretos, |     | L. Sosa, | A.  | Tang, S. | Wong, |
| [8] A.Bissacco,    | M.Cummins, | Y.Netzer, | andH.Neven. | Pho- |                                      |           |               |     |          |     |          |       |
toocr: Reading text in uncontrolled conditions. In ICCV, R.Young,K.Ashida,H.Nagai,M.Okamoto,H.Yamamoto,
2013. 1,2,6,7 H. Miyao, J. Zhu, W. Ou, C. Wolf, J. Jolion, L. Todoran,
|                                |     |                                |     |     | M.Worring,andX.Lin.                            |     |     | ICDAR2003robustreadingcom- |     |     |            |     |
| ------------------------------ | --- | ------------------------------ | --- | --- | ---------------------------------------------- | --- | --- | -------------------------- | --- | --- | ---------- | --- |
| [9] W.A.BurkhardandR.M.Keller. |     | Someapproachestobest-          |     |     |                                                |     |     |                            |     |     |            |     |
|                                |     |                                |     |     | petitions:entries,results,andfuturedirections. |     |     |                            |     |     | IJDAR,7(2- |     |
| matchfilesearching.            |     | Commun.ACM,16(4):230–236,1973. |     |     |                                                |     |     |                            |     |     |            |     |
|                                |     |                                |     |     | 3):105–122,2005.                               |     |     | 5                          |     |     |            |     |
4
[10] R. Collobert, K. Kavukcuoglu, and C. Farabet. Torch7: A [28] A.Mishra,K.Alahari,andC.V.Jawahar. Scenetextrecog-
matlab-likeenvironmentformachinelearning. InBigLearn, nitionusinghigherorderlanguagepriors. InBMVC,2012.
5,6,7
| NIPSWorkshop,2011. |     | 6   |     |     |     |     |     |     |     |     |     |     |
| ------------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
[11] F.A.Gers,N.N.Schraudolph,andJ.Schmidhuber. Learn- [29] A. Rebelo, I. Fujinaga, F. Paszkiewicz, A. R. S. Marc¸al,
ing precise timing with LSTM recurrent networks. JMLR, C. Guedes, and J. S. Cardoso. Optical music recognition:
3:115–143,2002. 3 state-of-the-artandopenissues.IJMIR,1(3):173–190,2012.
7
| [12] R.B.Girshick, | J.Donahue, | T.Darrell, | andJ.Malik. | Rich |                                                     |     |     |     |     |     |     |       |
| ------------------ | ---------- | ---------- | ----------- | ---- | --------------------------------------------------- | --- | --- | --- | --- | --- | --- | ----- |
|                    |            |            |             |      | [30] J.A.Rodr´ıguez-Serrano,A.Gordo,andF.Perronnin. |     |     |     |     |     |     | Label |
featurehierarchiesforaccurateobjectdetectionandsemantic
segmentation. InCVPR,2014. 1,3 embedding: A frugal baseline for text recognition. IJCV,
[13] V.Goel,A.Mishra,K.Alahari,andC.V.Jawahar. Wholeis 113(3):193–207,2015. 2,6,7
|                        |     |                            |     |     | [31] D.E.Rumelhart,G.E.Hinton,andR.J.Williams. |     |     |     |     |                     |     | Neuro- |
| ---------------------- | --- | -------------------------- | --- | --- | ---------------------------------------------- | --- | --- | --- | --- | ------------------- | --- | ------ |
| greaterthansumofparts: |     | Recognizingscenetextwords. |     | In  |                                                |     |     |     |     |                     |     |        |
|                        |     |                            |     |     | computing:Foundationsofresearch.               |     |     |     |     | chapterLearningRep- |     |        |
| ICDAR,2013.            | 6,7 |                            |     |     |                                                |     |     |     |     |                     |     |        |
[14] A.Gordo.Supervisedmid-levelfeaturesforwordimagerep- resentations by Back-propagating Errors, pages 696–699.
| resentation. | InCVPR,2015. | 2,6,7 |     |     | MITPress,1988. |     | 5   |     |     |     |     |     |
| ------------ | ------------ | ----- | --- | --- | -------------- | --- | --- | --- | --- | --- | --- | --- |
Ferna´ndez, [32] K. Simonyan and A. Zisserman. Very deep convolu-
| [15] A. Graves,                           | S.  | F. J. Gomez, | and J. Schmidhu- |     |        |          |     |             |       |              |     |       |
| ----------------------------------------- | --- | ------------ | ---------------- | --- | ------ | -------- | --- | ----------- | ----- | ------------ | --- | ----- |
|                                           |     |              |                  |     | tional | networks | for | large-scale | image | recognition. |     | CoRR, |
| ber. Connectionisttemporalclassification: |     |              | labellingunseg-  |     |        |          |     |             |       |              |     |       |
mented sequence data with recurrent neural networks. In abs/1409.1556,2014. 5
ICML,2006. 4,5 [33] B.SuandS.Lu. Accuratescenetextrecognitionbasedon
[16] A. Graves, M. Liwicki, S. Fernandez, R. Bertolami, recurrentneuralnetwork. InACCV,2014. 2,6,7
H. Bunke, and J. Schmidhuber. A novel connectionist [34] K. Wang, B. Babenko, and S. Belongie. End-to-end scene
system for unconstrained handwriting recognition. PAMI, textrecognition. InICCV,2011. 5,6,7
31(5):855–868,2009. 2 [35] T.Wang,D.J.Wu,A.Coates,andA.Y.Ng.End-to-endtext
[17] A.Graves,A.Mohamed,andG.E.Hinton. Speechrecogni- recognition with convolutional neural networks. In ICPR,
| tionwithdeeprecurrentneuralnetworks. |     |     | InICASSP,2013. |     |             |        |        |           |     |             |          |     |
| ------------------------------------ | --- | --- | -------------- | --- | ----------- | ------ | ------ | --------- | --- | ----------- | -------- | --- |
|                                      |     |     |                |     | 2012.       | 1,6,7  |        |           |     |             |          |     |
| 3                                    |     |     |                |     | [36] C.Yao, | X.Bai, | B.Shi, | andW.Liu. |     | Strokelets: | Alearned |     |
[18] S.HochreiterandJ.Schmidhuber.Longshort-termmemory. multi-scale representation for scene text recognition. In
| NeuralComputation,9(8):1735–1780,1997. |     |                     | 3            |     | CVPR,2014.                                             |     | 2,6,7 |     |     |     |     |     |
| -------------------------------------- | --- | ------------------- | ------------ | --- | ------------------------------------------------------ | --- | ----- | --- | --- | --- | --- | --- |
| [19] S.IoffeandC.Szegedy.              |     | Batchnormalization: | Accelerating |     |                                                        |     |       |     |     |     |     |     |
|                                        |     |                     |              |     | [37] M.D.Zeiler.ADADELTA:anadaptivelearningratemethod. |     |       |     |     |     |     |     |
deepnetworktrainingbyreducinginternalcovariateshift.In CoRR,abs/1212.5701,2012. 5
| ICML,2015. | 6   |     |     |     |     |     |     |     |     |     |     |     |
| ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |

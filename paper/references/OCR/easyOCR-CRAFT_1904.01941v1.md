|     |     |     | Character |     |     | Region | Awareness | for | Text | Detection |     |     |     |     |
| --- | --- | --- | --------- | --- | --- | ------ | --------- | --- | ---- | --------- | --- | --- | --- | --- |
YoungminBaek,BadoLee,DongyoonHan,SangdooYun,andHwalsukLee∗
ClovaAIResearch,NAVERCorp.
{youngmin.baek, bado.lee, dongyoon.han, sangdoo.yun, hwalsuk.lee}@navercorp.com
| 9102 rpA 3  ]VC.sc[  1v14910.4091:viXra |     |     | Abstract |     |     |     |     |     |     |     |     |     |     |     |
| --------------------------------------- | --- | --- | -------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
latnoziroH
| Scene                                               | text detection |             | methods        | based        | on         | neural    | networks  |        |     |     |     |     |     |     |
| --------------------------------------------------- | -------------- | ----------- | -------------- | ------------ | ---------- | --------- | --------- | ------ | --- | --- | --- | --- | --- | --- |
| have emerged                                        |                | recently    | and            | have shown   |            | promising | results.  |        |     |     |     |     |     |     |
| Previous                                            | methods        | trained     | with           | rigid        | word-level |           | bounding  |        |     |     |     |     |     |     |
| boxes exhibit                                       |                | limitations | in             | representing |            | the text  | region in |        |     |     |     |     |     |     |
| an arbitrary                                        | shape.         | In          | this           | paper, we    | propose    | a         | new scene |        |     |     |     |     |     |     |
| text detection                                      |                | method      | to effectively |              | detect     | text area | by ex-    |        |     |     |     |     |     |     |
| ploringeachcharacterandaffinitybetweencharacters.To |                |             |                |              |            |           |           | devruC |     |     |     |     |     |     |
overcomethelackofindividualcharacterlevelannotations,
ourproposedframeworkexploitsboththegivencharacter-
| level annotations |     | for           | synthetic | images   | and    | the      | estimated |     |     |     |     |     |     |     |
| ----------------- | --- | ------------- | --------- | -------- | ------ | -------- | --------- | --- | --- | --- | --- | --- | --- | --- |
| character-level   |     | ground-truths |           | for real | images | acquired | by        |     |     |     |     |     |     |     |
thelearnedinterimmodel.Inordertoestimateaffinitybe-
yrartibrA
| tween characters, |                | the | network | is        | trained   | with        | the newly |     |     |     |     |     |     |     |
| ----------------- | -------------- | --- | ------- | --------- | --------- | ----------- | --------- | --- | --- | --- | --- | --- | --- | --- |
| proposed          | representation |     | for     | affinity. | Extensive | experiments |           |     |     |     |     |     |     |     |
onsixbenchmarks,includingtheTotalTextandCTW-1500
|          |       |         |        |        |       |            |     |     |     | (a) |     | (b) |     |     |
| -------- | ----- | ------- | ------ | ------ | ----- | ---------- | --- | --- | --- | --- | --- | --- | --- | --- |
| datasets | which | contain | highly | curved | texts | in natural | im- |     |     |     |     |     |     |     |
ages, demonstrate that our character-level text detection Figure1.Visualizationofcharacter-leveldetectionusingCRAFT.
(a)Heatmapspredictedbyourproposedframework.(b)Detection
significantlyoutperformsthestate-of-the-artdetectors.Ac-
cordingtotheresults,ourproposedmethodguaranteeshigh resultsfortextsofvariousshape.
| flexibility | in detecting |     | complicated |     | scene | text images, | such |     |     |     |     |     |     |     |
| ----------- | ------------ | --- | ----------- | --- | ----- | ------------ | ---- | --- | --- | --- | --- | --- | --- | --- |
mostoftheexistingtextdatasetsdonotprovidecharacter-
asarbitrarily-oriented,curved,ordeformedtexts.
levelannotations,andtheworkneededtoobtaincharacter-
levelgroundtruthsistoocostly.
Inthispaper,weproposeanoveltextdetectorthatlocal-
1.Introduction
izestheindividualcharacterregionsandlinksthedetected
characterstoatextinstance.Ourframework,referredtoas
| Scene                                                | text | detection | has | attracted | much | attention | in the |       |           |        |           |     |          |        |
| ---------------------------------------------------- | ---- | --------- | --- | --------- | ---- | --------- | ------ | ----- | --------- | ------ | --------- | --- | -------- | ------ |
|                                                      |      |           |     |           |      |           |        |       | Character | Region | Awareness |     | For Text | detec- |
| computervisionfieldbecauseofitsnumerousapplications, |      |           |     |           |      |           |        | CRAFT | for       |        |           |     |          |        |
such as instant translation, image retrieval, scene parsing, tion, is designed with a convolutional neural network pro-
|     |     |     |     |     |     |     |     | ducing the | character | region | score | and affinity | score. | The |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------- | --------- | ------ | ----- | ------------ | ------ | --- |
geo-location,andblind-navigation.Recently,scenetextde-
tectors based on deep learning have shown promising per- region score is used to localize individual characters in
|          |         |     |        |         |         |         |          | the image, | and    | the affinity     | score | is used       | to group | each    |
| -------- | ------- | --- | ------ | ------- | ------- | ------- | -------- | ---------- | ------ | ---------------- | ----- | ------------- | -------- | ------- |
| formance | [8, 40, | 21, | 4, 11, | 10, 12, | 13, 17, | 24, 25, | 32, 26]. |            |        |                  |       |               |          |         |
|          |         |     |        |         |         |         |          | character  | into a | single instance. |       | To compensate |          | for the |
Thesemethodsmainlytraintheirnetworkstolocalizeword-
levelboundingboxes.However,theymaysufferindifficult lack of character-level annotations, we propose a weakly-
|     |     |     |     |     |     |     |     | supervised | learning | framework | that | estimates | character- |     |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------- | -------- | --------- | ---- | --------- | ---------- | --- |
cases,suchastextsthatarecurved,deformed,orextremely
long,whicharehardtodetectwithasingleboundingbox. levelgroundtruthsinexistingrealword-leveldatasets.
|                |          |                 |             |           |     |          |          | Figure. | 1 is   | a visualization |            | of CRAFT’s      | results | on  |
| -------------- | -------- | --------------- | ----------- | --------- | --- | -------- | -------- | ------- | ------ | --------------- | ---------- | --------------- | ------- | --- |
| Alternatively, |          | character-level |             | awareness |     | has many | advan-   |         |        |                 |            |                 |         |     |
|                |          |                 |             |           |     |          |          | various | shaped | texts. By       | exploiting | character-level |         | re- |
| tages when     | handling |                 | challenging | texts     | by  | linking  | the suc- |         |        |                 |            |                 |         |     |
cessive characters in a bottom-up manner. Unfortunately, gion awareness, texts in various shapes are easily repre-
|     |     |     |     |     |     |     |     | sented. We | demonstrate | extensive |     | experiments | on  | ICDAR |
| --- | --- | --- | --- | --- | --- | --- | --- | ---------- | ----------- | --------- | --- | ----------- | --- | ----- |
∗Correspondingauthor. datasets[15,14,28]tovalidateourmethod,andtheexperi-
1

mentsshowthattheproposedmethodoutperformsstate-of- Image Region score
Conv[1×1×16]
the-arttextdetectors.Furthermore,experimentsonMSRA- (h×w×3) (h/2×w/2×1)
Conv[3×3×16]
|     |     |     |     |     |     |     |     | VGG16-BN |     | Conv[3×3×32] |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | -------- | --- | ------------ | --- | --- |
TD500,CTW-1500,andTotalTextdatasets[36,38,3]show
|                                                    |     |     |     |     |     |     |            |     |     | Conv[3×3×32] |     | Affinity score |
| -------------------------------------------------- | --- | --- | --- | --- | --- | --- | ---------- | --- | --- | ------------ | --- | -------------- |
| thehighflexibilityoftheproposedmethodoncomplicated |     |     |     |     |     |     | ConvStage1 |     |     |              |     |                |
(h/2×w/2×1)
cases,suchaslong,curved,and/orarbitrarilyshapedtexts. (h/2×w/2×64) UpConvBlock
(h/2×w/2×32)
ConvStage2
Stage4
| 2.RelatedWork |     |     |     |     |     |     | (h/4×w/4×128) |     |     |     |     |     |
| ------------- | --- | --- | --- | --- | --- | --- | ------------- | --- | --- | --- | --- | --- |
UpSample(2x)
UpConvBlock
(h/4×w/4×64)
| The       | major | trend in      | scene | text detection |       | before the |               |     |     |     |        |     |
| --------- | ----- | ------------- | ----- | -------------- | ----- | ---------- | ------------- | --- | --- | --- | ------ | --- |
|           |       |               |       |                |       |            | ConvStage3    |     |     |     | Stage3 |     |
| emergence | of    | deep learning | was   | bottom-up,     | where | hand-      | (h/8×w/8×256) |     |     |     |        |     |
UpSample(2x)
craftedfeaturesweremostlyused–suchasMSER[27]or
UpConvBlock
SWT [5]– as a basic component. Recently, deep learning- (h/8×w/8×128) UpConvBlock
based text detectors have been proposed by adopting pop- ConvStage4 Stage2
(h/16×w/16×512)
Batch_norm
ular object detection/segmentation methods like SSD [20], UpSample(2x)
|                             |     |     |     |     |     |     |     |     |     | UpConvBlock |     | Conv[3×3×out_ch] |
| --------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ----------- | --- | ---------------- |
| FasterR-CNN[30],andFCN[23]. |     |     |     |     |     |     |     |     |     |             |     | Batch_norm       |
(h/16×w/16×256)
Conv[1×1×(out_ch×2)]
|                               |            |             |           |                      |              |           | ConvStage5      |     |     |     | Stage1 |         |
| ----------------------------- | ---------- | ----------- | --------- | -------------------- | ------------ | --------- | --------------- | --- | --- | --- | ------ | ------- |
| Regression-basedtextdetectors |            |             |           | Varioustextdetectors |              |           | (h/32×w/32×512) |     |     |     |        |         |
| using box                     | regression | adapted     |           | from popular         | object       | detec-    |                 |     |     |     |        |         |
|                               |            |             |           |                      |              |           | ConvStage6      |     |     |     |        | :Concat |
| tors have                     | been       | proposed.   | Unlike    | objects              | in general,  | texts     | (h/32×w/32×512) |     |     |     |        |         |
| are often                     | presented  | in          | irregular | shapes               | with various | as-       |                 |     |     |     |        |         |
| pect ratios.                  | To         | handle this | problem,  | TextBoxes            |              | [18] mod- |                 |     |     |     |        |         |
Figure2.Schematicillustrationofournetworkarchitecture.
| ified convolutional |     | kernels | and | anchor boxes | to  | effectively |     |     |     |     |     |     |
| ------------------- | --- | ------- | --- | ------------ | --- | ----------- | --- | --- | --- | --- | --- | --- |
capture various text shapes. DMPNet [22] tried to further Most methods detect text with words as its unit, but
reduce the problem by incorporating quadrilateral sliding defining the extents to a word for detection is non-trivial
windows. In recent, Rotation-Sensitive Regression Detec- since words can be separated by various criteria, such as
tor(RSDD)[19]whichmakesfulluseofrotation-invariant meaning, spaces or color. In addition, the boundary of
features by actively rotating the convolutional filters was the word segmentation cannot be strictly defined, so the
proposed. However, there is a structural limitation to cap- wordsegmentitselfhasnodistinctsemanticmeaning.This
turingallpossibleshapesthatexistinthewildwhenusing ambiguity in the word annotation dilutes the meaning of
thisapproach. the ground truth for both regression and segmentation ap-
proaches.
| Segmentation-based |          |          | text detectors |     | Another            | common |                 |     |      |           |       |                  |
| ------------------ | -------- | -------- | -------------- | --- | ------------------ | ------ | --------------- | --- | ---- | --------- | ----- | ---------------- |
|                    |          |          |                |     |                    |        | Character-level |     | text | detectors | Zhang | et al. [39] pro- |
| approach           | is based | on works | dealing        |     | with segmentation, |        |                 |     |      |           |       |                  |
posedacharacterleveldetectorusingtextblockcandidates
whichaimstoseektextregionsatthepixellevel.Theseap-
distilledbyMSER[27].ThefactthatitusesMSERtoiden-
proachesthatdetecttextsbyestimatingwordboundingar-
tifyindividualcharacterslimitsitsdetectionrobustnessun-
| eas, such | as Multi-scale |     | FCN [7], | Holistic-prediction |     | [37], |     |     |     |     |     |     |
| --------- | -------------- | --- | -------- | ------------------- | --- | ----- | --- | --- | --- | --- | --- | --- |
dercertainsituations,suchassceneswithlowcontrast,cur-
| and PixelLink |     | [4] have | also been | proposed | using | segmen- |     |     |     |     |     |     |
| ------------- | --- | -------- | --------- | -------- | ----- | ------- | --- | --- | --- | --- | --- | --- |
vature,andlightreflection.Yaoetal.[37]usedaprediction
| tation as | their | basis. SSTD | [8] | tried to | benefit | from both |        |                |     |            |       |                  |
| --------- | ----- | ----------- | --- | -------- | ------- | --------- | ------ | -------------- | --- | ---------- | ----- | ---------------- |
|           |       |             |     |          |         |           | map of | the characters |     | along with | a map | of text word re- |
theregressionandsegmentationapproachesbyusinganat-
|         |           |            |     |              |      |            | gions and    | linking | orientations | that        | require   | character level |
| ------- | --------- | ---------- | --- | ------------ | ---- | ---------- | ------------ | ------- | ------------ | ----------- | --------- | --------------- |
| tention | mechanism | to enhance |     | text related | area | via reduc- |              |         |              |             |           |                 |
|         |           |            |     |              |      |            | annotations. | Instead | of           | an explicit | character | level predic-   |
ingbackgroundinterferenceonthefeaturelevel.Recently,
|     |     |     |     |     |     |     | tion, Seglink |     | [32] hunts | for text | grids | (partial text seg- |
| --- | --- | --- | --- | --- | --- | --- | ------------- | --- | ---------- | -------- | ----- | ------------------ |
TextSnake[24]wasproposedtodetecttextinstancesbypre-
|     |     |     |     |     |     |     | ments) | and associates |     | these segments |     | with an additional |
| --- | --- | --- | --- | --- | --- | --- | ------ | -------------- | --- | -------------- | --- | ------------------ |
dictingthetextregionandthecenterlinetogetherwithge-
linkprediction.EventhoughMaskTextSpotter[25]predicts
ometryattributes.
acharacter-levelprobabilitymap,itwasusedfortextrecog-
End-to-end text detectors An end-to-end approach nitioninsteadofspottingindividualcharacters.
trainsthedetectionandrecognitionmodulessimultaneously ThisworkisinspiredbytheideaofWordSup[12],which
soastoenhancedetectionaccuracybyleveragingtherecog- usesaweaklysupervisedframeworktotrainthecharacter-
nition result. FOTS [21] and EAA [10] concatenate pop- leveldetector.However,adisadvantageofWordsupisthat
ular detection and recognition methods, and train them in the character representation is formed in rectangular an-
an end-to-end manner. Mask TextSpotter [25] took advan- chors, making it vulnerable to perspective deformation of
tageoftheirunifiedmodeltotreattherecognitiontaskasa characters induced by varying camera viewpoints. More-
semantic segmentation problem. It is obvious that training over,itisboundbytheperformanceofthebackbonestruc-
withtherecognitionmodulehelpsthetextdetectorbemore ture (i.e. using SSD and being limited by the number of
robusttotext-likebackgroundclutters. anchorboxesandtheirsizes).

|     |                         |     |     | Character Boxes |     |      |     |     |     |     | Region Score GT |     |     |
| --- | ----------------------- | --- | --- | --------------- | --- | ---- | --- | --- | --- | --- | --------------- | --- | --- |
|     | Affinity Box Generation |     |     |                 |     | Each |     |     |     |     |                 |     |     |
Character
Score Generation Module
Box
Transformed
|     |               |     |     |     |     |     | A box | 2D Gaussian  |     |     |     |     |     |
| --- | ------------- | --- | --- | --- | --- | --- | ----- | ------------ | --- | --- | --- | --- | --- |
|     | Character box |     |     |     |     |     |       | Perspective  |     |     |     |     |     |
Transform
|     | Affinity box              |     |     |                |     | Each     |             |     |     |     |                   |     |     |
| --- | ------------------------- | --- | --- | -------------- | --- | -------- | ----------- | --- | --- | --- | ----------------- | --- | --- |
|     | Center of a character box |     |     |                |     | Affinity | 2D Gaussian |     |     |     |                   |     |     |
|     | Center of a triangle      |     |     | Affinity Boxes |     | Box      |             |     |     |     | Affinity Score GT |     |     |
Figure3.Illustrationofgroundtruthgenerationprocedureinourframework.Wegenerategroundtruthlabelsfromasyntheticimagethat
hascharacterlevelannotations.
3.Methodology consuming. Since character bounding boxes on an image
|     |     |     |     |     |     |     | are generally | distorted |     | via perspective |     | projections, | we use |
| --- | --- | --- | --- | --- | --- | --- | ------------- | --------- | --- | --------------- | --- | ------------ | ------ |
Ourmainobjectiveistopreciselylocalizeeachindivid-
thefollowingstepstoapproximateandgeneratetheground
ualcharacterinnaturalimages.Tothisend,wetrainadeep
truthforboththeregionscoreandtheaffinityscore:1)pre-
| neural      | network | to predict  | character   | regions | and the           | affin- |                      |     |           |     |          |      |            |
| ----------- | ------- | ----------- | ----------- | ------- | ----------------- | ------ | -------------------- | --- | --------- | --- | -------- | ---- | ---------- |
|             |         |             |             |         |                   |        | pare a 2-dimensional |     | isotropic |     | Gaussian | map; | 2) compute |
| ity between |         | characters. | Since there | is no   | public character- |        |                      |     |           |     |          |      |            |
perspectivetransformbetweentheGaussianmapregionand
| level | dataset | available, | the model | is trained | in a | weakly- |     |     |     |     |     |     |     |
| ----- | ------- | ---------- | --------- | ---------- | ---- | ------- | --- | --- | --- | --- | --- | --- | --- |
eachcharacterbox;3)warpGaussianmaptotheboxarea.
supervisedmanner.
|     |     |     |     |     |     |     | For the | ground | truths | of the | affinity | score, | the affinity |
| --- | --- | --- | --- | --- | --- | --- | ------- | ------ | ------ | ------ | -------- | ------ | ------------ |
3.1.Architecture boxesaredefinedusingadjacentcharacterboxes,asshown
inFig.3.Bydrawingdiagonallinestoconnectoppositecor-
A fully convolutional network architecture based on nersofeachcharacterbox,wecangeneratetwotriangles–
| VGG-16 | [34] | with batch | normalization |     | is adopted | as our |     |     |     |     |     |     |     |
| ------ | ---- | ---------- | ------------- | --- | ---------- | ------ | --- | --- | --- | --- | --- | --- | --- |
whichwewillrefertoastheupperandlowercharactertri-
backbone.Ourmodelhasskipconnectionsinthedecoding angles.Then,foreachadjacentcharacterboxpair,anaffin-
part,whichissimilartoU-net[31]inthatitaggregateslow- ityboxisgeneratedbysettingthecentersoftheupperand
level features. The final output has two channels as score lowertrianglesascornersofthebox.
maps: the region score and the affinity score. The network Theproposedgroundtruthdefinitionenablesthemodel
architectureisschematicallyillustratedinFig.2.
todetectlargeorlong-lengthtextinstancessufficiently,de-
|     |     |     |     |     |     |     | spite using | small | receptive | fields. | On  | the other | hand, pre- |
| --- | --- | --- | --- | --- | --- | --- | ----------- | ----- | --------- | ------- | --- | --------- | ---------- |
3.2.Training
viousapproacheslikeboxregressionrequirealargerecep-
3.2.1 GroundTruthLabelGeneration tivefieldinsuchcases.Ourcharacter-leveldetectionmakes
|     |     |     |     |     |     |     | it possible | for convolutional |     | filters | to  | focus | only on intra- |
| --- | --- | --- | --- | --- | --- | --- | ----------- | ----------------- | --- | ------- | --- | ----- | -------------- |
Foreachtrainingimage,wegeneratethegroundtruthlabel
|         |        |           |              |       |                 |     | character | and inter-character, |     |     | instead | of the | entire text in- |
| ------- | ------ | --------- | ------------ | ----- | --------------- | --- | --------- | -------------------- | --- | --- | ------- | ------ | --------------- |
| for the | region | score and | the affinity | score | with character- |     | stance.   |                      |     |     |         |        |                 |
levelboundingboxes.Theregionscorerepresentstheprob-
| ability | that | the given pixel | is the | center | of the character, |     |                                 |     |     |     |     |     |     |
| ------- | ---- | --------------- | ------ | ------ | ----------------- | --- | ------------------------------- | --- | --- | --- | --- | --- | --- |
|         |      |                 |        |        |                   |     | 3.2.2 Weakly-SupervisedLearning |     |     |     |     |     |     |
andtheaffinityscorerepresentsthecenterprobabilityofthe
spacebetweenadjacentcharacters. Unlike synthetic datasets, real images in a dataset usu-
Unlike a binary segmentation map, which labels each ally have word-level annotations. Here, we generate char-
pixeldiscretely,weencodetheprobabilityofthecharacter acter boxes from each word-level annotation in a weakly-
| center | with | a Gaussian | heatmap. | This | heatmap representa- |     |            |         |     |            |     |      |                |
| ------ | ---- | ---------- | -------- | ---- | ------------------- | --- | ---------- | ------- | --- | ---------- | --- | ---- | -------------- |
|        |      |            |          |      |                     |     | supervised | manner, | as  | summarized | in  | Fig. | 4. When a real |
tionhasbeenusedinotherapplications,suchasinposees- imagewithword-levelannotationsisprovided,thelearned
timationworks[1,29]duetoitshighflexibilitywhendeal- interim model predicts the character region score of the
ingwithgroundtruthregionsthatarenotrigidlybounded. cropped word images to generate character-level bound-
Weusetheheatmaprepresentationtolearnboththeregion ing boxes. In order to reflect the reliability of the interim
scoreandtheaffinityscore. model’s prediction, the value of the confidence map over
Fig.3summarizesthelabelgenerationpipelineforasyn- each word box is computed proportional to the number of
theticimage.ComputingtheGaussiandistributionvaluedi- thedetectedcharactersdividedbythenumberoftheground
rectlyforeachpixelwithintheboundingboxisverytime- truthcharacters,whichisusedforthelearningweightdur-

Splitting
(6/6)
| Cropped |     |     |     |     |     |     |     | Characters |     |     |     |     |     |
| ------- | --- | --- | --- | --- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- |
(5/7)
(5/6)
Confidence map
Loss
| Real  Image |     |     |     |     |     |     |     |     | Pseudo GT |     |     |     |     |
| ----------- | --- | --- | --- | --- | --- | --- | --- | --- | --------- | --- | --- | --- | --- |
Generate Pseudo-GT
Loss
Train with Real Image
Train with Synthetic Image
Synthetic Image
Synthetic GT
Figure4.Illustrationoftheoveralltrainingstreamfortheproposedmethod.Trainingiscarriedoutusingbothrealandsyntheticimagesin
aweakly-supervisedfashion.
| ingtraining. |       |            |           |     |               |           | Wordbox |     |     |     |     |     |     |
| ------------ | ----- | ---------- | --------- | --- | ------------- | --------- | ------- | --- | --- | --- | --- | --- | --- |
| Fig. 6       | shows | the entire | procedure |     | for splitting | the char- |         |     |     |     |     |     |     |
Epoch #1
| acters. First, | the    | word-level | images    |         | are cropped | from the     | Epoch #2 |     |     |     |     |     |     |
| -------------- | ------ | ---------- | --------- | ------- | ----------- | ------------ | -------- | --- | --- | --- | --- | --- | --- |
| original       | image. | Second,    | the model | trained | up          | to date pre- |          |     |     |     |     |     |     |
Epoch #3
dictstheregionscore.Third,thewatershedalgorithm[35]
Epoch #4
| isusedtosplitthecharacterregions,whichisusedtomake |     |     |     |     |     |     | ... |     |     | ... |     |     |     |
| -------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
thecharacterboundingboxescoveringregions.Finally,the
Epoch #10
coordinatesofthecharacterboxesaretransformedbackinto
Charbox
| the original | image | coordinates |     | using | the inverse | transform |     |     |     |     |     |     |     |
| ------------ | ----- | ----------- | --- | ----- | ----------- | --------- | --- | --- | --- | --- | --- | --- | --- |
Figure5.Characterregionscoremapsduringtraining.
fromthecroppingstep.Thepseudo-groundtruths(pseudo-
GTs)fortheregionscoreandtheaffinityscorecanbegen-
| erated by | the | steps described |     | in Fig. | 3 using | the obtained |                                |     |     |     |                  |     |     |
| --------- | --- | --------------- | --- | ------- | ------- | ------------ | ------------------------------ | --- | --- | --- | ---------------- | --- | --- |
|           |     |                 |     |         |         |              | andthepixel-wiseconfidencemapS |     |     |     | foranimageiscom- |     |     |
c
quadrilateralcharacter-levelboundingboxes.
putedas,
| When | the model | is  | trained | using | weak-supervision, | we  |     |     |     |     |     |     |     |
| ---- | --------- | --- | ------- | ----- | ----------------- | --- | --- | --- | --- | --- | --- | --- | --- |
(cid:40)
| are compelled |     | to train | with incomplete |     | pseudo-GTs. | If the |     |     |     |            |         |     |     |
| ------------- | --- | -------- | --------------- | --- | ----------- | ------ | --- | --- | --- | ---------- | ------- | --- | --- |
|               |     |          |                 |     |             |        |     |     |     | s conf (w) | p∈R(w), |     |     |
model is trained with inaccurate region scores, the output S (p)= (2)
|            |         |         |           |            |     |               |     |     | c   | 1   | otherwise, |     |     |
| ---------- | ------- | ------- | --------- | ---------- | --- | ------------- | --- | --- | --- | --- | ---------- | --- | --- |
| might be   | blurred | within  | character | regions.   | To  | prevent this, |     |     |     |     |            |     |     |
| we measure | the     | quality | of each   | pseudo-GTs |     | generated by  |     |     |     |     |            |     |     |
wherepdenotesthepixelintheregionR(w).Theobjective
| the model. | Fortunately, |     | there | is a very | strong | cue in the |     |     |     |     |     |     |     |
| ---------- | ------------ | --- | ----- | --------- | ------ | ---------- | --- | --- | --- | --- | --- | --- | --- |
Lisdefinedas,
textannotation,whichisthewordlength.Inmostdatasets,
thetranscriptionofwordsisprovidedandthelengthofthe (cid:88) (cid:0) (p)−S∗(p)||2(cid:1)
|     |     |     |     |     |     |     | L=  | S (p)· | ||S (p)−S∗(p)||2+||S |     |     |     | ,   |
| --- | --- | --- | --- | --- | --- | --- | --- | ------ | -------------------- | --- | --- | --- | --- |
|     |     |     |     |     |     |     |     | c      | r                    | r   | 2   | a a | 2   |
wordscanbeusedtoevaluatetheconfidenceofthepseudo-
p
| GTs. |     |     |     |     |     |     |     |     |     |     |     |     | (3) |
| ---- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
whereS∗(p)andS∗(p)denotethepseudo-groundtruthre-
Foraword-levelannotatedsamplewofthetrainingdata,
|     |     |     |     |     |     |     |     | r   | a   |     |     |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
letR(w)andl(w)betheboundingboxregionandtheword gion score and affinity map, respectively, and S (p) and
r
|     |     |     |     |     |     |     | S (p) |     |     | region | score | affinity | score, |
| --- | --- | --- | --- | --- | --- | --- | ----- | --- | --- | ------ | ----- | -------- | ------ |
length of the sample w, respectively. Through the charac- a denote the predicted and
tersplittingprocess,wecanobtaintheestimatedcharacter respectively.Whentrainingwithsyntheticdata,wecanob-
bounding boxes and their corresponding length of charac- taintherealgroundtruth,soS (p)issetto1.
c
terslc(w).Thentheconfidencescores
conf (w)forthesam- As training is performed, the CRAFT model can pre-
plewiscomputedas, dict characters more accurately, and the confidence scores
s (w)aregraduallyincreasedaswell.Fig.5showsthe
conf
|     |     |     |     |     |     |     | character | region | score | map during | training. | At the | early |
| --- | --- | --- | --- | --- | --- | --- | --------- | ------ | ----- | ---------- | --------- | ------ | ----- |
l(w)−min(l(w),|l(w)−lc(w)|) stages of training, the region scores are relatively low for
| s    | (w)= |     |     |      |     | , (1) |                                                    |     |     |     |     |     |     |
| ---- | ---- | --- | --- | ---- | --- | ----- | -------------------------------------------------- | --- | --- | --- | --- | --- | --- |
| conf |      |     |     | l(w) |     |       | unfamiliartextinnaturalimages.Themodellearnstheap- |     |     |     |     |     |     |

Word-level annotation Character-level annotation
Character split
| Cropping |          |     |     |     |              |     |                    | Unwarping     |
| -------- | -------- | --- | --- | --- | ------------ | --- | ------------------ | ------------- |
|          | Word box |     |     |     | Region score |     | Watershed labeling | Character box |
Figure6.Charactersplitprocedureforachievingcharacter-levelannotationfromword-levelannotation:1)croptheword-levelimage;2)
predicttheregionscore;3)applythewatershedalgorithm;4)getthecharacterboundingboxes;5)unwarpthecharacterboundingboxes.
pearancesofnewtexts,suchasirregularfonts,andsynthe- Scanning direction
sizedtextsthathaveadifferentdatadistributionagainstthat
QuadBox
oftheSynthTextdataset.
| If  | the confidence |     | score s | (w) | is below | 0.5, the esti- |     |     |
| --- | -------------- | --- | ------- | --- | -------- | -------------- | --- | --- |
conf
matedcharacterboundingboxesshouldbeneglectedsince
| they have | adverse | effects | when | training | the model. | In this |     |     |
| --------- | ------- | ------- | ---- | -------- | ---------- | ------- | --- | --- |
q
| case,weassumethewidthoftheindividualcharacteriscon- |     |     |     |     |     |     | q   |     |
| --------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- |
Polygon
stantandcomputethecharacter-levelpredictionsbysimply
dividingthewordregionR(w)bythenumberofcharacters
| l(w). | Then, s conf | (w) | is set | to 0.5 | to learn unseen | appear- |     |     |
| ----- | ------------ | --- | ------ | ------ | --------------- | ------- | --- | --- |
: Character region
ancesoftexts.
: Local maxima along scanning direction
: Center line of local maxima
3.3.Inference : Line of control points (tilted from local maxima)
: Control pointsof text polygon
Attheinferencestage,thefinaloutputcanbedelivered
: Polygon text instance
| in various | shapes, | such | as word | boxes | or character | boxes, |     |     |
| ---------- | ------- | ---- | ------- | ----- | ------------ | ------ | --- | --- |
andfurtherpolygons.FordatasetslikeICDAR,theevalua- Figure7.Polygongenerationforarbitrarily-shapedtexts.
tionprotocolisword-levelintersection-over-union(IoU),so
here we describe how to make word-level bounding boxes NotethatanadvantageofCRAFTisthatitdoesnotneed
QuadBox from the predicted S r and S a through a simple any further post-processing methods, like Non-Maximum
yeteffectivepost-processingstep. Suppression (NMS). Since we have image blobs of word
Thepost-processingforfindingboundingboxesissum- regionsseparatedbyCCL,theboundingboxforawordis
marized as follows. First, the binary map M covering the simplydefinedbythesingleenclosingrectangle.Onadif-
M(p)issetto1ifS (p) > τ ferent note, our character linking process is conducted at
| imageisinitializedwith0. |     |     |     |     |     | r r |     |     |
| ------------------------ | --- | --- | --- | --- | --- | --- | --- | --- |
or S (p) > τ , where τ is the region threshold and τ is apixel-level,whichdiffersfromotherlinking-basedmeth-
| a   | a   |     | r   |     |     | a   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
the affinity threshold. Second, Connected Component La- ods [32, 12] relying on searching relations between text
componentsexplicitly.
| beling | (CCL) | on M | is performed. |     | Lastly, QuadBox | is ob- |     |     |
| ------ | ----- | ---- | ------------- | --- | --------------- | ------ | --- | --- |
tainedbyfindingarotatedrectanglewiththeminimumarea Additionally,wecangenerateapolygonaroundtheen-
enclosingtheconnectedcomponentscorrespondingtoeach tire character region to deal with curved texts effectively.
ofthelabels.ThefunctionslikeconnectedComponentsand TheprocedureofpolygongenerationisillustratedinFig.7.
minAreaRect provided by OpenCV can be applied for this The first step is to find the local maxima line of character
| purpose. |     |     |     |     |     |     | regionsalongthescanningdirection,asshowninthefigure |     |
| -------- | --- | --- | --- | --- | --- | --- | --------------------------------------------------- | --- |

|     |                |     | IC13(DetEval) |     | IC15  |     |     | IC17 |     | MSRA-TD500 |     |     |      |
| --- | -------------- | --- | ------------- | --- | ----- | --- | --- | ---- | --- | ---------- | --- | --- | ---- |
|     | Method         |     |               |     |       |     |     |      |     |            |     |     | FPS  |
|     |                |     | R P           | H   | R P   | H   | R   | P    | H   | R          | P   | H   |      |
|     | Zhangetal.[39] |     | 78 88         | 83  | 43 71 | 54  | -   |      | - - | 67         | 83  | 74  | 0.48 |
Yaoetal.[37] 80.2 88.8 84.3 58.7 72.3 64.8 - - - 75.3 76.5 75.9 1.61
SegLink[32] 83.0 87.7 85.3 76.8 73.1 75.0 - - - 70 86 77 20.6
|     | SSTD[8]     |     | 86 89     | 88        | 73 80 | 77   | -   |     | - - | -   |     | - - | 7.7 |
| --- | ----------- | --- | --------- | --------- | ----- | ---- | --- | --- | --- | --- | --- | --- | --- |
|     | Wordsup[12] |     | 87.5 93.3 | 90.3 77.0 | 79.3  | 78.2 | -   |     | - - | -   |     | - - | 1.9 |
EAST∗[40]
|     |                  |     | - -       | - 78.3    | 83.3  | 80.7 | -   |     | - - | 67.4 | 87.3 | 76.1 | 13.2 |
| --- | ---------------- | --- | --------- | --------- | ----- | ---- | --- | --- | --- | ---- | ---- | ---- | ---- |
|     | Heetal.[11]      |     | 81 92     | 86        | 80 82 | 81   | -   |     | - - | 70   | 77   | 74   | 1.1  |
|     | R2CNN[13]        |     | 82.6 93.6 | 87.7 79.7 | 85.6  | 82.5 | -   |     | - - | -    |      | - -  | 0.4  |
|     | TextSnake[24]    |     | - -       | - 80.4    | 84.9  | 82.6 | -   |     | - - | 73.9 | 83.2 | 78.3 | 1.1  |
|     | TextBoxes++∗[17] |     | 86 92     | 89 78.5   | 87.8  | 82.9 | -   |     | - - | -    |      | - -  | 2.3  |
|     | EAA[10]          |     | 87 88     | 88        | 83 84 | 83   | -   |     | - - | -    |      | - -  | -    |
MaskTextSpotter[25] 88.1 94.1 91.0 81.2 85.8 83.4 - - - - - - 4.8
PixelLink∗[4] 87.5 88.6 88.1 82.0 85.5 83.7 - - - 73.2 83.0 77.8 3.0
|     | RRD∗[19] |     | 86 92 | 89 80.0 | 88.0 | 83.8 | -   |     | - - | 73  | 87  | 79  | 10  |
| --- | -------- | --- | ----- | ------- | ---- | ---- | --- | --- | --- | --- | --- | --- | --- |
Lyuetal.∗[26] 84.4 92.0 88.0 79.7 89.5 84.3 70.6 74.3 72.4 76.2 87.6 81.5 5.7
|     | FOTS[21] |     | - - | 87.3 82.0 | 88.8 | 85.3 | 57.5 | 79.5 | 66.7 | -   |     | - - | 23.9 |
| --- | -------- | --- | --- | --------- | ---- | ---- | ---- | ---- | ---- | --- | --- | --- | ---- |
CRAFT(ours) 93.1 97.4 95.2 84.3 89.8 86.9 68.2 80.6 73.9 78.2 88.2 82.9 8.6
Table1.Resultsonquadrilateral-typedatasets,suchasICDARandMSRA-TD500.∗denotetheresultsbasedonmulti-scaletests.Methods
initalicareresultssolelyfromthedetectionofend-to-endmodelsforafaircomparison.R,P,andHrefertorecall,precisionandH-mean,
respectively.Thebestscoreishighlightedinbold.FPSisforreferenceonlybecausetheexperimentalenvironmentsaredifferent.Wereport
thebestFPSs,eachofwhichwasreportedintheoriginalpaper.
witharrowsinblue.Thelengthsofthelocalmaximalines TotalText CTW-1500
Method
| areequallysetasthemaximumlengthamongthemtopre- |     |     |     |     |     |     |     |     | R   | P   | H   | R   | P H |
| ---------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
vent the final polygon result from becoming uneven. The CTD+TLOC[38] - - - 69.8 77.4 73.4
lineconnectingallthecenterpointsofthelocalmaximais MaskSpotter[25] 55.0 69.0 61.3 - - -
calledthecenterline,showninyellow.Then,thelocalmax-
|     |       |                |                  |               |      |     | TextSnake[24] |     | 74.5 | 82.7 | 78.4 | 85.3 | 67.9 75.6 |
| --- | ----- | -------------- | ---------------- | ------------- | ---- | --- | ------------- | --- | ---- | ---- | ---- | ---- | --------- |
| ima | lines | are rotated to | be perpendicular | to the center | line |     |               |     |      |      |      |      |           |
|     |       |                |                  |               |      |     | CRAFT(ours)   |     | 79.9 | 87.6 | 83.6 | 81.1 | 86.0 83.5 |
toreflectthetiltangleofcharacters,asexpressedbythered
arrows.Theendpointsofthelocalmaximalinesarethecan-
Table2.Resultsonpolygon-typedatasets,suchasTotalTextand
didates for the control points of the text polygon. To fully CTW-1500.R,PandHrefertorecall,precisionandH-mean,re-
coverthetextregion,wemovethetwoouter-mosttiltedlo- spectively.Thebestscoreishighlightedinbold.
| cal | maxima | lines outward | along the | local maxima | center |     |     |     |     |     |     |     |     |
| --- | ------ | ------------- | --------- | ------------ | ------ | --- | --- | --- | --- | --- | --- | --- | --- |
line,makingthefinalcontrolpoints(greendots). IC15, the text regions in IC17 are also annotated by the 4
verticesofquadrilaterals.
| 4.Experiment |     |     |     |     |     | MSRA-TD500 |     |     | (TD500) | contains | 500 | natural | images, |
| ------------ | --- | --- | --- | --- | --- | ---------- | --- | --- | ------- | -------- | --- | ------- | ------- |
whicharesplitinto300trainingimagesand200testingim-
4.1.Datasets
|     |     |     |     |     |     | ages, | collected | both | indoors | and | outdoors | using | a pocket |
| --- | --- | --- | --- | --- | --- | ----- | --------- | ---- | ------- | --- | -------- | ----- | -------- |
ICDAR2013(IC13)wasreleasedduringtheICDAR2013 camera. The images contain English and Chinese scripts.
Robust Reading Competition for focused scene text detec- Textregionsareannotatedbyrotatedrectangles.
|     |     |     |     |     |     | TotalText |     | (TotalText), | recently | presented |     | in ICDAR | 2017, |
| --- | --- | --- | --- | --- | --- | --------- | --- | ------------ | -------- | --------- | --- | -------- | ----- |
tion,consistingofhigh-resolutionimages,229fortraining
and233fortesting,containingtextsinEnglish.Theanno- contains1255trainingand300testingimages.Itespecially
providescurvedtexts,whichareannotatedbypolygonsand
tationsareatword-levelusingrectangularboxes.
ICDAR2015 (IC15) was introduced in the ICDAR 2015 word-leveltranscriptions.
Robust Reading Competition for incidental scene text de- CTW-1500(CTW)consistsof1000trainingand500test-
|     |     |     |     |     |     | ing | images. | Every | image | has curved | text | instances, | which |
| --- | --- | --- | --- | --- | --- | --- | ------- | ----- | ----- | ---------- | ---- | ---------- | ----- |
tection,consistingof1000trainingimagesand500testing
images, both with texts in English. The annotations are at areannotatedbypolygonswith14vertices.
thewordlevelusingquadrilateralboxes.
4.2.Trainingstrategy
ICDAR2017(IC17)contains7,200trainingimages,1,800
validationimages,and9,000testingimageswithtextsin9 The training procedure includes two steps: we first use
languagesformulti-lingualscenetextdetection.Similarto the SynthText dataset [6] to train the network for 50k iter-

ations,theneachbenchmarkdatasetisadoptedtofine-tune Method IC13 IC15 IC17
themodel.Some“DONOTCARE”textregionsinICDAR
MaskTextSpotter[25] 91.7 86.0 -
2015 and ICDAR 2017 datasets are ignored in training by
EAA[10] 90 87 -
settings (w)to0.WeusetheADAM[16]optimizerin
conf
FOTS[21] 92.8 89.8 70.8
alltrainingprocesses.Formulti-GPUtraining,thetraining
andsupervisionGPUsareseparated,andpseudo-GTsgen- CRAFT(ours) 95.2 86.9 73.9
erated by the supervision GPUs are stored in the memory.
During fine-tuning, the SynthText dataset is also used at a Table 3. H-mean comparison with end-to-end methods. Our
method is not trained in an end-to-end manner, yet shows com-
rateof1:5tomakesurethatthecharacterregionsaresurely
parableresults,orevenoutperformspopularmethods.
separated. In order to filter out texture-like texts in natural
scenes, On-line Hard Negative Mining [33] is applied at a
ratio of 1:3. Also, basic data augmentation techniques like
whichcomplicatestextareacroppingforsplittingcharacter
crops,rotations,and/orcolorvariationsareapplied.
boxesduringweakly-supervisedtraining.Consequently,we
Weakly-supervised training requires two types of data; onlyusedthetrainingimagesfromIC13andIC17,andfine-
quadrilateral annotations for cropping word images and tuningwasnotconductedtolearnthetrainingimagespro-
transcriptions for calculating word length. The datasets videdbythesedatasets.Attheinferencestep,weusedthe
meeting these conditions are IC13, IC15, and IC17. Other polygon generation post-processing from the region score
datasetssuchasMSRA-TD500,TotalText,andCTW-1500 tocopewiththeprovidedpolygon-typeannotations.
donotmeettherequirements.MSRA-TD500doesnotpro- Theexperimentsforthesedatasetsareperformedwitha
videtranscriptions,whileTotalTextandCTW-1500provide singleimageresolution,too.Thelongersidesoftheimages
polygon annotations only. Therefore, we trained CRAFT within TotalText and CTW-1500 are resized to 1280 and
onlyontheICDARdatasets,andtestedontheotherswith- 1024, respectively. The experimental results for polygon-
out fine-tuning. Two different models are trained with the typedatasetsareshowninTable2.Theindividual-character
ICDARdatasets.ThefirstmodelistrainedonIC15toeval- localization ability of CRAFT enables us to achieve more
uate IC15 only. The second model is trained on both IC13 robust and superior performance in detecting arbitrarily
and IC17 together, which is used for evaluating the other shaped texts compared to other methods. Particularly, the
five datasets. No extra images are used for training. The TotalText dataset has a variety of deformations, including
numberofiterationsforfine-tuningissetto25k. curved texts as shown in Fig. 8, for which adequate in-
ference by quadrilateral-based text detectors is infeasible.
4.3.ExperimentalResults
Therefore,averylimitednumberofmethodscanbeevalu-
Quadrilateral-type datasets (ICDARs, and MSRA- atedonthosedatasets.
TD500)Allexperimentsareperformedwithasingleimage IntheCTW-1500dataset’scase,twodifficultcharacter-
resolution. The longer side of the images in IC13, IC15, istics coexist, namely annotations that are provided at the
IC17, and MSRA-TD500 are resized to 960, 2240, 2560, line-level and are of arbitrary polygons. To aid CRAFT in
and 1600, respectively. Table 1 lists the h-mean scores of suchcases,asmalllinkrefinementnetwork,whichwecall
various methods on ICDAR and MSRA-TD500 datasets. the LinkRefiner, is used in conjunction with CRAFT. The
Tohaveafaircomparisonwithend-to-endmethods,wein- input of the LinkRefiner is a concatenation of the region
clude their detection-only results by referring to the origi- score,theaffinityscore,andtheintermediatefeaturemapof
nalpapers.Weachievestate-of-the-artperformancesonall CRAFT, and the output is a refined affinity score adjusted
the datasets. In addition, CRAFT runs at 8.6 FPS on IC13 for long texts. To combine characters, the refined affinity
dataset, which is comparatively fast, thanks to the simple scoreisusedinsteadoftheoriginalaffinityscore,thenthe
yeteffectivepost-processing. polygongenerationisperformedinthesamewayasitwas
ForMSRA-TD500,annotationsareprovidedattheline- performedforTotalText.OnlyLinkRefineristrainedonthe
level,includingthespacesbetweenwordsinthebox.There- CTW-1500datasetwhilefreezingCRAFT.Thedetailedim-
fore, a post-processing step for combining word boxes is plementationofLinkRefinerisaddressedinthesupplemen-
applied.Iftherightsideofoneboxandtheleftsideofan- tary materials. As shown in Table 2, the proposed method
other box are close enough, the two boxes are combined achievesstate-of-the-artperformance.
together. Even though fine-tuning is not performed on the
4.4.Discussions
TD500trainingset,CRAFToutperformsallothermethods
asshowninTable1. RobustnesstoScaleVarianceWesolelyperformedsingle-
Polygon-typedatasets(TotalText,CTW-1500)Itischal- scaleexperimentsonallthedatasets,eventhoughthesizeof
lengingtodirectlytrainthemodelonTotalTextandCTW- textsarehighlydiverse.Thisisdifferentfromthemajority
1500 because their annotations are in polygonal in shape, ofothermethods,whichrelyonmulti-scaleteststohandle

Figure8.ResultsontheTotalTextdataset.Firstrow:eachcolumnshowstheinputimage(top)withitsrespectiveregionscoremap(bottom
left)andaffinitymap(bottomright).Secondrow:eachcolumnonlyshowstheinputimage(left)anditsregionscoremap(right).
thescalevarianceproblem.Thisadvantagecomesfromthe capturing general characteristics of texts, rather than over-
propertyofourmethodlocalizingindividualcharacters,not fittingtoaparticulardataset.
| the whole  | text. | The relatively |           | small | receptive  | field  | is suf- |     |     |     |     |     |     |
| ---------- | ----- | -------------- | --------- | ----- | ---------- | ------ | ------- | --- | --- | --- | --- | --- | --- |
| ficient to | cover | a single       | character |       | in a large | image, | which   |     |     |     |     |     |     |
5.Conclusion
makesCRAFTrobustindetectingscalevarianttexts.
| Multi-language |             | issue | The   | IC17 dataset |          | contains | Bangla   |         |          |         |               |        |        |
| -------------- | ----------- | ----- | ----- | ------------ | -------- | -------- | -------- | ------- | -------- | ------- | ------------- | ------ | ------ |
|                |             |       |       |              |          |          |          | We have | proposed | a novel | text detector | called | CRAFT, |
| and Arabic     | characters, |       | which | are not      | included | in       | the syn- |         |          |         |               |        |        |
whichcandetectindividualcharactersevenwhencharacter-
| thetic text | dataset. | Moreover, |     | both | languages | are | difficult |     |     |     |     |     |     |
| ----------- | -------- | --------- | --- | ---- | --------- | --- | --------- | --- | --- | --- | --- | --- | --- |
levelannotationsarenotgiven.Theproposedmethodpro-
tosegmentintocharactersindividuallybecauseeverychar-
|          |         |            |            |     |           |       |     | vides the | character | region          | score and the | character | affin-      |
| -------- | ------- | ---------- | ---------- | --- | --------- | ----- | --- | --------- | --------- | --------------- | ------------- | --------- | ----------- |
| acter is | written | cursively. | Therefore, |     | our model | could | not |           |           |                 |               |           |             |
|          |         |            |            |     |           |       |     | ity score | that,     | together, fully | cover various |           | text shapes |
distinguishBanglaandArabiccharactersaswellasitdoes
|                |     |          |     |           |         |       |       | in a bottom-up |     | manner. Since | real datasets | provided | with |
| -------------- | --- | -------- | --- | --------- | ------- | ----- | ----- | -------------- | --- | ------------- | ------------- | -------- | ---- |
| Latin, Korean, |     | Chinese, | and | Japanese. | In East | Asian | char- |                |     |               |               |          |      |
character-levelannotationsarerare,weproposedaweakly-
| acters’ cases, | they | can | be easily | separated |     | with a | constant |            |          |        |                |               |     |
| -------------- | ---- | --- | --------- | --------- | --- | ------ | -------- | ---------- | -------- | ------ | -------------- | ------------- | --- |
|                |      |     |           |           |     |        |          | supervised | learning | method | that generates | pseudo-ground |     |
width,whichhelpstrainthemodeltohighperformancevia
truthesfromaninterimmodel.CRAFTshowsstate-of-the-
weakly-supervision.
artperformancesonmostpublicdatasetsanddemonstrates
| Comparison | with | End-to-end |     | methods |     | Our method | is  |     |     |     |     |     |     |
| ---------- | ---- | ---------- | --- | ------- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- |
generalizationabilitybyshowingtheseperformanceswith-
| trained          | with the | ground | truth            | boxes      | only for | detection, | but    |                  |               |               |             |            |              |
| ---------------- | -------- | ------ | ---------------- | ---------- | -------- | ---------- | ------ | ---------------- | ------------- | ------------- | ----------- | ---------- | ------------ |
|                  |          |        |                  |            |          |            |        | out fine-tuning. |               | As our future | work, we    | hope       | to train our |
| it is comparable |          | with   | other end-to-end |            | methods, | as         | shown  |                  |               |               |             |            |              |
|                  |          |        |                  |            |          |            |        | model with       | a recognition |               | model in an | end-to-end | fashion      |
| in Table.        | 3. From  | the    | analysis         | of failure | cases,   | we         | expect |                  |               |               |             |            |              |
toseewhethertheperformance,robustness,andgeneraliz-
ourmodeltobenefitfromtherecognitionresults,especially
|          |        |       |       |     |           |               |     | ability of | CRAFT | translates | to a better | scene text | spotting |
| -------- | ------ | ----- | ----- | --- | --------- | ------------- | --- | ---------- | ----- | ---------- | ----------- | ---------- | -------- |
| when the | ground | truth | words | are | separated | by semantics, |     |            |       |            |             |            |          |
systemthatcanbeappliedinmoregeneralsettings.
ratherthanvisualcues.
Generalization ability Our method achieved state-of-the- Acknowledgements. The authors would like to thank
artperformanceson3differentdatasetswithoutadditional Beomyoung Kim, Daehyun Nam, and Donghyun Kim for
fine-tuning.Thisdemonstratesthatourmodeliscapableof helpingwithextensiveexperiments.

References [18] M.Liao,B.Shi,X.Bai,X.Wang,andW.Liu. Textboxes:A
fasttextdetectorwithasingledeepneuralnetwork.InAAAI,
[1] Z.Cao,T.Simon,S.-E.Wei,andY.Sheikh. Realtimemulti- pages4161–4167,2017. 2
person2dposeestimationusingpartaffinityfields.InCVPR,
|                           |     |     |     |     |     | [19] M.   | Liao, Z.   | Zhu, B. | Shi, G.-s.   | Xia,  | and X. | Bai.       | Rotation- |
| ------------------------- | --- | --- | --- | --- | --- | --------- | ---------- | ------- | ------------ | ----- | ------ | ---------- | --------- |
| pages1302–1310.IEEE,2017. |     |     |     | 3   |     |           |            |         |              |       |        |            |           |
|                           |     |     |     |     |     | sensitive | regression |         | for oriented | scene | text   | detection. | In        |
[2] L.-C. Chen, G. Papandreou, I. Kokkinos, K. Murphy, and CVPR,pages5909–5918,2018. 2,6
A. L. Yuille. Deeplab: Semantic image segmentation with [20] W.Liu,D.Anguelov,D.Erhan,C.Szegedy,S.Reed,C.-Y.
deep convolutional nets, atrous convolution, and fully con- Fu,andA.C.Berg. Ssd:Singleshotmultiboxdetector. In
| nectedcrfs. | PAMI,40(4):834–848,2018. |     |     | 11  |     |                                |     |     |     |     |     |     |     |
| ----------- | ------------------------ | --- | --- | --- | --- | ------------------------------ | --- | --- | --- | --- | --- | --- | --- |
|             |                          |     |     |     |     | ECCV,pages21–37.Springer,2016. |     |     |     |     | 2   |     |     |
[3] C. K. Ch’ng and C. S. Chan. Total-text: A comprehensive [21] X.Liu,D.Liang,S.Yan,D.Chen,Y.Qiao,andJ.Yan.Fots:
datasetforscenetextdetectionandrecognition. InICDAR, Fastorientedtextspottingwithaunifiednetwork. InCVPR,
volume1,pages935–942.IEEE,2017. 2 pages5676–5685,2018. 1,2,6,7
|              |         |        |        |                 |           | [22] Y. | Liu and | L. Jin. Deep | matching |     | prior network: |     | Toward |
| ------------ | ------- | ------ | ------ | --------------- | --------- | ------- | ------- | ------------ | -------- | --- | -------------- | --- | ------ |
| [4] D. Deng, | H. Liu, | X. Li, | and D. | Cai. Pixellink: | Detecting |         |         |              |          |     |                |     |        |
scenetextviainstancesegmentation. InAAAI,2018. 1,2,6 tightermulti-orientedtextdetection. InCVPR,pages3454–
|     |     |     |     |     |     | 3461,2017. |     | 2   |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | ---------- | --- | --- | --- | --- | --- | --- | --- |
[5] B.Epshtein,E.Ofek,andY.Wexler.Detectingtextinnatural
|                                       |     |            |         |                   |             | [23] J.Long,E.Shelhamer,andT.Darrell. |     |          |        |        | Fullyconvolutional |     |         |
| ------------------------------------- | --- | ---------- | ------- | ----------------- | ----------- | ------------------------------------- | --- | -------- | ------ | ------ | ------------------ | --- | ------- |
| sceneswithstrokewidthtransform.       |     |            |         | InCVPR,pages2963– |             |                                       |     |          |        |        |                    |     |         |
|                                       |     |            |         |                   |             | networksforsemanticsegmentation.      |     |          |        |        | InCVPR,pages3431–  |     |         |
| 2970.IEEE,2010.                       |     | 2          |         |                   |             |                                       |     |          |        |        |                    |     |         |
| [6] A.Gupta,A.Vedaldi,andA.Zisserman. |     |            |         | Syntheticdatafor  |             | 3440,2015.                            |     | 2        |        |        |                    |     |         |
|                                       |     |            |         |                   |             | [24] S. Long,                         | J.  | Ruan, W. | Zhang, | X. He, | W. Wu,             | and | C. Yao. |
| text localisation                     |     | in natural | images. | In CVPR,          | pages 2315– |                                       |     |          |        |        |                    |     |         |
Textsnake:Aflexiblerepresentationfordetectingtextofar-
| 2324,2016. | 6   |     |     |     |     |     |     |     |     |     |     |     |     |
| ---------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
bitraryshapes.arXivpreprintarXiv:1807.01544,2018.1,2,
[7] D.He,X.Yang,C.Liang,Z.Zhou,G.Alexander,I.Ororbia,
6
| D.Kifer,andC.L.Giles. |     |     | Multi-scalefcnwithcascadedin- |     |     |                                        |     |     |     |     |     |               |     |
| --------------------- | --- | --- | ----------------------------- | --- | --- | -------------------------------------- | --- | --- | --- | --- | --- | ------------- | --- |
|                       |     |     |                               |     |     | [25] P.Lyu,M.Liao,C.Yao,W.Wu,andX.Bai. |     |     |     |     |     | Masktextspot- |     |
stanceawaresegmentationforarbitraryorientedwordspot-
ter:Anend-to-endtrainableneuralnetworkforspottingtext
| tinginthewild.                              |     | InCVPR,pages474–483,2017. |     |     | 2      |       |           |         |       |          |                   |     |     |
| ------------------------------------------- | --- | ------------------------- | --- | --- | ------ | ----- | --------- | ------- | ----- | -------- | ----------------- | --- | --- |
|                                             |     |                           |     |     |        | with  | arbitrary | shapes. | arXiv | preprint | arXiv:1807.02242, |     |     |
| [8] P.He,W.Huang,T.He,Q.Zhu,Y.Qiao,andX.Li. |     |                           |     |     | Single | 2018. | 1,2,6,7   |         |       |          |                   |     |     |
shottextdetectorwithregionalattention.InICCV,volume6, [26] P.Lyu,C.Yao,W.Wu,S.Yan,andX.Bai. Multi-oriented
| 2017.      | 1,2,6     |          |     |                  |          |            |               |                             |            |                 |     |        |      |
| ---------- | --------- | -------- | --- | ---------------- | -------- | ---------- | ------------- | --------------------------- | ---------- | --------------- | --- | ------ | ---- |
|            |           |          |     |                  |          | scene      | textdetection |                             | via corner | localizationand |     | region | seg- |
| [9] T. He, | W. Huang, | Y. Qiao, | and | J. Yao. Accurate | text lo- |            |               |                             |            |                 |     |        |      |
|            |           |          |     |                  |          | mentation. |               | InCVPR,pages7553–7563,2018. |            |                 |     | 1,6    |      |
calizationinnaturalimagewithcascadedconvolutionaltext [27] J.Matas,O.Chum,M.Urban,andT.Pajdla. Robustwide-
network. arXivpreprintarXiv:1603.09423,2016. 11 baselinestereofrommaximallystableextremalregions. Im-
[10] T.He,Z.Tian,W.Huang,C.Shen,Y.Qiao,andC.Sun. An ageandVisionComputing,22(10):761–767,2004. 2
end-to-endtextspotterwithexplicitalignmentandattention. [28] N. Nayef, F. Yin, I. Bizid, H. Choi, Y. Feng, D. Karatzas,
InCVPR,pages5020–5029,2018. 1,2,6,7 Z.Luo,U.Pal,C.Rigaud,J.Chazalon,etal. Icdar2017ro-
[11] W.He,X.-Y.Zhang,F.Yin,andC.-L.Liu. Deepdirectre- bustreadingchallengeonmulti-lingualscenetextdetection
|                    |                    |     |       |                 |          | andscriptidentification-rrc-mlt. |     |     |     | InICDAR,volume1,pages |     |     |     |
| ------------------ | ------------------ | --- | ----- | --------------- | -------- | -------------------------------- | --- | --- | --- | --------------------- | --- | --- | --- |
| gression           | for multi-oriented |     | scene | text detection. | In CVPR, |                                  |     |     |     |                       |     |     |     |
|                    |                    |     |       |                 |          | 1454–1459.IEEE,2017.             |     |     | 1   |                       |     |     |     |
| pages745–753,2017. |                    | 1,6 |       |                 |          |                                  |     |     |     |                       |     |     |     |
[12] H. Hu, C. Zhang, Y. Luo, Y. Wang, J. Han, and E. Ding. [29] A. Newell, K. Yang, and J. Deng. Stacked hourglass net-
worksforhumanposeestimation.InECCV,pages483–499.
| Wordsup:       | Exploiting   | word | annotations | for | character based |                |     |                  |     |        |      |               |     |
| -------------- | ------------ | ---- | ----------- | --- | --------------- | -------------- | --- | ---------------- | --- | ------ | ---- | ------------- | --- |
|                |              |      |             |     |                 | Springer,2016. |     | 3                |     |        |      |               |     |
| textdetection. | InICCV,2017. |      | 1,2,5,6     |     |                 |                |     |                  |     |        |      |               |     |
|                |              |      |             |     |                 | [30] S. Ren,   | K.  | He, R. Girshick, |     | and J. | Sun. | Faster r-cnn: | to- |
[13] Y.Jiang,X.Zhu,X.Wang,S.Yang,W.Li,H.Wang,P.Fu,
|                         |                                            |     |                                |     |     | wards   | real-time                | object      | detection | with   | region | proposal | net-     |
| ----------------------- | ------------------------------------------ | --- | ------------------------------ | --- | --- | ------- | ------------------------ | ----------- | --------- | ------ | ------ | -------- | -------- |
| andZ.Luo.               | R2cnn:rotationalregioncnnfororientationro- |     |                                |     |     |         |                          |             |           |        |        |          |          |
|                         |                                            |     |                                |     |     | works.  | PAMI,(6):1137–1149,2017. |             |           |        | 2      |          |          |
| bustscenetextdetection. |                                            |     | arXivpreprintarXiv:1706.09579, |     |     |         |                          |             |           |        |        |          |          |
|                         |                                            |     |                                |     |     | [31] O. | Ronneberger,             | P. Fischer, |           | and T. | Brox.  | U-net:   | Convolu- |
| 2017.                   | 1,6                                        |     |                                |     |     |         |                          |             |           |        |        |          |          |
tionalnetworksforbiomedicalimagesegmentation.InMIC-
| [14] D. Karatzas,        | L.                                | Gomez-Bigorda, |                           | A. Nicolaou,       | S. Ghosh, |                                 |     |         |     |                         |                   |     |     |
| ------------------------ | --------------------------------- | -------------- | ------------------------- | ------------------ | --------- | ------------------------------- | --- | ------- | --- | ----------------------- | ----------------- | --- | --- |
|                          |                                   |                |                           |                    |           | CAI,pages234–241.Springer,2015. |     |         |     |                         | 3                 |     |     |
| A. Bagdanov,             | M.                                | Iwamura,       | J.                        | Matas, L. Neumann, | V. R.     |                                 |     |         |     |                         |                   |     |     |
|                          |                                   |                |                           |                    |           | [32] B.Shi,X.Bai,andS.Belongie. |     |         |     | Detectingorientedtextin |                   |     |     |
| Chandrasekhar,S.Lu,etal. |                                   |                | Icdar2015competitiononro- |                    |           |                                 |     |         |     |                         |                   |     |     |
|                          |                                   |                |                           |                    |           | naturalimagesbylinkingsegments. |     |         |     |                         | InCVPR,pages3482– |     |     |
| bustreading.             | InICDAR,pages1156–1160.IEEE,2015. |                |                           |                    | 1         |                                 |     |         |     |                         |                   |     |     |
|                          |                                   |                |                           |                    |           | 3490.IEEE,2017.                 |     | 1,2,5,6 |     |                         |                   |     |     |
[15] D.Karatzas,F.Shafait,S.Uchida,M.Iwamura,L.G.iBig- [33] A.Shrivastava,A.Gupta,andR.Girshick. Trainingregion-
orda,S.R.Mestre,J.Mas,D.F.Mota,J.A.Almazan,and basedobjectdetectorswithonlinehardexamplemining. In
L.P.DeLasHeras. Icdar2013robustreadingcompetition. CVPR,pages761–769,2016.
7
| InICDAR,pages1484–1493.IEEE,2013. |     |     |     | 1   |     |         |          |        |            |      |      |               |     |
| --------------------------------- | --- | --- | --- | --- | --- | ------- | -------- | ------ | ---------- | ---- | ---- | ------------- | --- |
|                                   |     |     |     |     |     | [34] K. | Simonyan | and A. | Zisserman. | Very | deep | convolutional |     |
[16] D. P. Kingma and J. Ba. Adam: A method for stochastic networksforlarge-scaleimagerecognition. InICLR,2015.
| optimization. | InICLR,2015. |     | 7   |     |     | 3   |     |     |     |     |     |     |     |
| ------------- | ------------ | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
[17] M. Liao, B. Shi, and X. Bai. Textboxes++: A single-shot [35] L. Vincent and P. Soille. Watersheds in digital spaces: an
orientedscenetextdetector. ImageProcessing,27(8):3676– efficientalgorithmbasedonimmersionsimulations. PAMI,
| 3690,2018. | 1,6 |     |     |     |     | (6):583–598,1991. |     | 4   |     |     |     |     |     |
| ---------- | --- | --- | --- | --- | --- | ----------------- | --- | --- | --- | --- | --- | --- | --- |

| [36] C.Yao,X.Bai,W.Liu,Y.Ma,andZ.Tu.    |                |          |                         | Detectingtexts |         |
| --------------------------------------- | -------------- | -------- | ----------------------- | -------------- | ------- |
| ofarbitraryorientationsinnaturalimages. |                |          |                         | InCVPR,pages   |         |
| 1083–1090.IEEE,2012.                    |                |          | 2                       |                |         |
| [37] C.                                 | Yao, X. Bai,   | N. Sang, | X. Zhou, S. Zhou,       | and            | Z. Cao. |
| Scene                                   | text detection | via      | holistic, multi-channel | prediction.    |         |
| arXivpreprintarXiv:1606.09002,2016.     |                |          | 2,6                     |                |         |
[38] L.Yuliang,J.Lianwen,Z.Shuaitao,andZ.Sheng.Detecting
| curvetextinthewild:Newdatasetandnewsolution. |     |     |        |     | arXiv |
| -------------------------------------------- | --- | --- | ------ | --- | ----- |
| preprintarXiv:1712.02170,2017.               |     |     | 2,6,11 |     |       |
[39] Z.Zhang,C.Zhang,W.Shen,C.Yao,W.Liu,andX.Bai.
| Multi-oriented              | text                                          | detection | with fully convolutional |     | net-    |
| --------------------------- | --------------------------------------------- | --------- | ------------------------ | --- | ------- |
| works.                      | InCVPR,pages4159–4167,2016.                   |           |                          | 2,6 |         |
| [40] X.                     | Zhou, C. Yao,                                 | H. Wen,   | Y. Wang, S. Zhou,        | W.  | He, and |
| J.Liang.                    | East:anefficientandaccuratescenetextdetector. |           |                          |     |         |
| InCVPR,pages2642–2651,2017. |                                               |           | 1,6                      |     |         |

A.LinkRefinerforCTW-1500dataset
CRAFT
|     |             | Region score  |     | Affinity score |     | Stage4 Block |               |     |                                             |     |     |     |
| --- | ----------- | ------------- | --- | -------------- | --- | ------------ | ------------- | --- | ------------------------------------------- | --- | --- | --- |
|     |             | (h/2×w/2×1)   |     | (h/2×w/2×1)    |     | (h/2×w/2×32) |               |     |                                             |     |     |     |
|     | LinkRefiner |               |     | Conv[3×3×64]   |     | Conv         | [ 3 × 3 ×128] |     |                                             |     |     |     |
|     |             |               |     |                |     |              | r a t e= R    |     | : Polygon annotation and its control points |     |     |     |
Conv[3×3×64]
|     |     |     |     |              |     | Conv[1×1×128] |     |     | : Ground truth for the LinkRefiner |     |     |     |
| --- | --- | --- | --- | ------------ | --- | ------------- | --- | --- | ---------------------------------- | --- | --- | --- |
|     |     |     |     | Conv[3×3×64] |     | Conv[1×1×1]   |     |     |                                    |     |     |     |
ASPP (R)
Figure10.GroundtruthgenerationforLinkRefiner.
|     |     | ASPP (6) | ASPP (12) | ASPP (18) |     | ASPP (24) |     |     |     |     |     |     |
| --- | --- | -------- | --------- | --------- | --- | --------- | --- | --- | --- | --- | --- | --- |
S
|     |     |     |     |            |     |         |     | Fig. 11. Very | challenging | image | samples with long | and |
| --- | --- | --- | --- | ---------- | --- | ------- | --- | ------------- | ----------- | ----- | ----------------- | --- |
|     |     |     |     | Link score |     | :Concat |     |               |             |       |                   |     |
(h/2×w/2×1) S :Element-wise Sum curved texts are successfully detected by the proposed
|     |     |     |     |     |     |     |     | method. Moreover, | with | our polygon | representation, | the |
| --- | --- | --- | --- | --- | --- | --- | --- | ----------------- | ---- | ----------- | --------------- | --- |
Figure9.SchematicillustrationofLinkRefinerarchitecture. curved images can be rectified into straight text images,
whicharealsoshowninFig.11.Webelievethisabilityfor
rectificationcanfurtherbeofuseforrecognitiontasks.
|       | CTW-1500 | dataset | [38]            | provides |                | polygon-only | annota-      |     |     |     |     |     |
| ----- | -------- | ------- | --------------- | -------- | -------------- | ------------ | ------------ | --- | --- | --- | --- | --- |
| tions | without  | text    | transcriptions. |          | Furthermore,   |              | annotations  |     |     |     |     |     |
| of    | CTW-1500 | are     | provided        | at       | the line-level |              | and does not |     |     |     |     |     |
considerspacesasseparationcues.Thisisfarfromouras-
| sumption |     | of affinity, | which | is  | that the | score | for affinity is |     |     |     |     |     |
| -------- | --- | ------------ | ----- | --- | -------- | ----- | --------------- | --- | --- | --- | --- | --- |
zeroforcharacterswithaspacebetweenthem.
Toobtainasingle-longpolygonfromthedetectedchar-
| acters,    | we     | employ       | a shallow | network      |              | for link    | refinement,    |     |     |     |     |     |
| ---------- | ------ | ------------ | --------- | ------------ | ------------ | ----------- | -------------- | --- | --- | --- | --- | --- |
| so         | called | LinkRefiner. | The       | architecture |              | of the      | LinkRefiner    |     |     |     |     |     |
| is         | shown  | in Fig.      | 9. The    | input        | of the       | LinkRefiner | is a con-      |     |     |     |     |     |
| catenation |        | of the       | region    | score,       | the affinity |             | score, and the |     |     |     |     |     |
intermediatefeaturemapfromthenetwork,thatistheout-
putofStage4oftheoriginalCRAFTmodel.AtrousSpatial
PyramidPooling(ASPP)in[2]isadoptedtoensurealarge
| receptive |     | field for | combining | distant |     | characters | and words |     |     |     |     |     |
| --------- | --- | --------- | --------- | ------- | --- | ---------- | --------- | --- | --- | --- | --- | --- |
ontothesametextline.
ForthegroundtruthoftheLinkRefiner,linesaresimply
drawnbetweenthecentersofthepairedcontrolpointsofthe
annotatedpolygons,whichissimilartothetextlinegener-
ationusedin[9].Thewidthofeachlineisproportionalto
thedistancebetweenpairedcontrolpoints.Thegroundtruth
| generationfortheLinkRefiner |     |             |     |         | isillustratedinFig.10.The |          |               |     |     |     |     |     |
| --------------------------- | --- | ----------- | --- | ------- | ------------------------- | -------- | ------------- | --- | --- | --- | --- | --- |
| output                      | of  | the model   | is  | called  | the link                  | score.   | For training, |     |     |     |     |     |
| only                        | the | LinkRefiner | is  | trained | on the                    | CTW-1500 | training      |     |     |     |     |     |
dataset,whilefreezingCRAFT.
|        | After       | training, | we have    | the    | outputs  | produced | by the         |     |     |     |     |     |
| ------ | ----------- | --------- | ---------- | ------ | -------- | -------- | -------------- | --- | --- | --- | --- | --- |
| model, | which       | are       | the region | score, | the      | affinity | score, and     |     |     |     |     |     |
| the    | link score. | Here,     | the        | link   | score is | used     | instead of the |     |     |     |     |     |
originalaffinityscore,andthetextpolygonisobtaineden-
tirelythroughthesameprocessasdonewithTotalText.The
| CRAFT       | model | localizes |          | the individual |            | characters, | and the        |     |     |     |     |     |
| ----------- | ----- | --------- | -------- | -------------- | ---------- | ----------- | -------------- | --- | --- | --- | --- | --- |
| LinkRefiner |       | model     | combines | the            | characters |             | as well as the |     |     |     |     |     |
wordsseparatedbyspaces,whicharerequiredbytheCTW-
1500evaluation.
|     | The results | on  | the | CTW-1500 | dataset |     | are shown in |     |     |     |     |     |
| --- | ----------- | --- | --- | -------- | ------- | --- | ------------ | --- | --- | --- | --- | --- |

Figure11.ResultsonCTW-1500dataset.Foreachcluster:theinputimage(top),regionscore(middleleft),linkscore(middleright),and
theresultingrectifiedpolygonsforcurvedtexts(bottom,belowarrow)areshown.Notethattheaffinityscoresarenotrenderedandare
unusedintheCTW-1500dataset.

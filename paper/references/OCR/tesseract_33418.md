An Overview of the Tesseract OCR Engine
Ray Smith
Google Inc.
theraysmith@gmail.com
Abstract 2. Architecture
The Tesseract OCR engine, as was the HP Research Since HP had independently-developed page layout
Prototype in the UNLV Fourth Annual Test of OCR analysis technology that was used in products, (and
Accuracy[1], is described in a comprehensive therefore not released for open-source) Tesseract never
overview. Emphasis is placed on aspects that are novel needed its own page layout analysis. Tesseract
or at least unusual in an OCR engine, including in therefore assumes that its input is a binary image with
particular the line finding, features/classification optional polygonal text regions defined.
methods, and the adaptive classifier. Processing follows a traditional step-by-step
pipeline, but some of the stages were unusual in their
day, and possibly remain so even now. The first step is
1. Introduction – Motivation and History a connected component analysis in which outlines of
the components are stored. This was a computationally
Tesseract is an open-source OCR engine that was expensive design decision at the time, but had a
developed at HP between 1984 and 1994. Like a super- significant advantage: by inspection of the nesting of
nova, it appeared from nowhere for the 1995 UNLV outlines, and the number of child and grandchild
Annual Test of OCR Accuracy [1], shone brightly with outlines, it is simple to detect inverse text and
its results, and then vanished back under the same recognize it as easily as black-on-white text. Tesseract
cloak of secrecy under which it had been developed. was probably the first OCR engine able to handle
Now for the first time, details of the architecture and white-on-black text so trivially. At this stage, outlines
algorithms can be revealed. are gathered together, purely by nesting, into Blobs.
Tesseract began as a PhD research project [2] in HP Blobs are organized into text lines, and the lines and
Labs, Bristol, and gained momentum as a possible regions are analyzed for fixed pitch or proportional
software and/or hardware add-on for HP’s line of text. Text lines are broken into words differently
flatbed scanners. Motivation was provided by the fact according to the kind of character spacing. Fixed pitch
that the commercial OCR engines of the day were in text is chopped immediately by character cells.
their infancy, and failed miserably on anything but the Proportional text is broken into words using definite
best quality print. spaces and fuzzy spaces.
After a joint project between HP Labs Bristol, and Recognition then proceeds as a two-pass process. In
HP’s scanner division in Colorado, Tesseract had a the first pass, an attempt is made to recognize each
significant lead in accuracy over the commercial word in turn. Each word that is satisfactory is passed to
engines, but did not become a product. The next stage an adaptive classifier as training data. The adaptive
of its development was back in HP Labs Bristol as an classifier then gets a chance to more accurately
investigation of OCR for compression. Work recognize text lower down the page.
concentrated more on improving rejection efficiency Since the adaptive classifier may have learned
than on base-level accuracy. At the end of this project, something useful too late to make a contribution near
at the end of 1994, development ceased entirely. The the top of the page, a second pass is run over the page,
engine was sent to UNLV for the 1995 Annual Test of in which words that were not recognized well enough
OCR Accuracy[1], where it proved its worth against are recognized again.
the commercial engines of the time. In late 2005, HP A final phase resolves fuzzy spaces, and checks
released Tesseract for open source. It is now available alternative hypotheses for the x-height to locate small-
at http://code.google.com/p/tesseract-ocr. cap text.

3. Line and Word Finding Fig.1 shows an example of a line of text with a
fitted baseline, descender line, meanline and ascender
3.1. Line Finding line. All these lines are “parallel” (the y separation is a
constant over the entire length) and slightly curved.
The ascender line is cyan (prints as light gray) and the
The line finding algorithm is one of the few parts of
black line above it is actually straight. Close inspection
Tesseract that has previously been published [3]. The
shows that the cyan/gray line is curved relative to the
line finding algorithm is designed so that a skewed
straight black line above it.
page can be recognized without having to de-skew,
thus saving loss of image quality. The key parts of the
3.3. Fixed Pitch Detection and Chopping
process are blob filtering and line construction.
Assuming that page layout analysis has already
provided text regions of a roughly uniform text size, a Tesseract tests the text lines to determine whether
simple percentile height filter removes drop-caps and they are fixed pitch. Where it finds fixed pitch text,
vertically touching characters. The median height Tesseract chops the words into characters using the
approximates the text size in the region, so it is safe to pitch, and disables the chopper and associator on these
filter out blobs that are smaller than some fraction of words for the word recognition step. Fig. 2 shows a
the median height, being most likely punctuation, typical example of a fixed-pitch word.
diacritical marks and noise.
The filtered blobs are more likely to fit a model of
non-overlapping, parallel, but sloping lines. Sorting
and processing the blobs by x-coordinate makes it
possible to assign blobs to a unique text line, while Fig. 2. A fixed-pitch chopped word.
tracking the slope across the page, with greatly reduced
danger of assigning to an incorrect text line in the 3.4. Proportional Word Finding
presence of skew. Once the filtered blobs have been
assigned to lines, a least median of squares fit [4] is Non-fixed-pitch or proportional text spacing is a
used to estimate the baselines, and the filtered-out highly non-trivial task. Fig. 3 illustrates some typical
blobs are fitted back into the appropriate lines. problems. The gap between the tens and units of
The final step of the line creation process merges ‘11.9%’ is a similar size to the general space, and is
blobs that overlap by at least half horizontally, putting certainly larger than the kerned space between ‘erated’
diacritical marks together with the correct base and and ‘junk’. There is no horizontal gap at all between
correctly associating parts of some broken characters. the bounding boxes of ‘of’ and ‘financial’. Tesseract
solves most of these problems by measuring gaps in a
3.2. Baseline Fitting limited vertical range between the baseline and mean
line. Spaces that are close to the threshold at this stage
Once the text lines have been found, the baselines are made fuzzy, so that a final decision can be made
are fitted more precisely using a quadratic spline. This after word recognition.
was another first for an OCR system, and enabled
Tesseract to handle pages with curved baselines [5],
which are a common artifact in scanning, and not just
at book bindings.
The baselines are fitted by partitioning the blobs
into groups with a reasonably continuous displacement Fig. 3. Some difficult word spacing.
for the original straight baseline. A quadratic spline is
fitted to the most populous partition, (assumed to be
4. Word Recognition
the baseline) by a least squares fit. The quadratic spline
has the advantage that this calculation is reasonably
Part of the recognition process for any character
stable, but the disadvantage that discontinuities can
recognition engine is to identify how a word should be
arise when multiple spline segments are required. A
segmented into characters. The initial segmentation
more traditional cubic spline [6] might work better.
output from line finding is classified first. The rest of
the word recognition step applies only to non-fixed-
pitch text.
Fig. 1. An example of a curved fitted baseline.

4.1 Chopping Joined Characters When the A* segmentation search was first
implemented in about 1989, Tesseract’s accuracy on
While the result from a word (see section 6) is broken characters was well ahead of the commercial
unsatisfactory, Tesseract attempts to improve the result engines of the day. Fig. 5 is a typical example. An
by chopping the blob with worst confidence from the essential part of that success was the character
character classifier. Candidate chop points are found classifier that could easily recognize broken characters.
from concave vertices of a polygonal approximation
[2] of the outline, and may have either another concave 5. Static Character Classifier
vertex opposite, or a line segment. It may take up to 3
pairs of chop points to successfully separate joined 5.1. Features
characters from the ASCII set.
An early version of Tesseract used topological
features developed from the work of Shillman et. al.
[7-8] Though nicely independent of font and size, these
features are not robust to the problems found in real-
life images, as Bokser [9] describes. An intermediate
idea involved the use of segments of the polygonal
approximation as features, but this approach is also not
robust to damaged characters. For example, in Fig.
Fig. 4. Candidate chop points and chop.
6(a), the right side of the shaft is in two main pieces,
but in Fig. 6(b) there is just a single piece.
Fig. 4 shows a set of candidate chop points with
arrows and the selected chop as a line across the
outline where the ‘r’ touches the ‘m’.
Chops are executed in priority order. Any chop that
fails to improve the confidence of the result is undone,
but not completely discarded so that the chop can be
re-used later by the associator if needed.
4.2. Associating Broken Characters
When the potential chops have been exhausted, if
Fig. 6. (a) Pristine ‘h, (b) broken ‘h’, (c)
the word is still not good enough, it is given to the
features matched to prototypes.
associator. The associator makes an A* (best first)
search of the segmentation graph of possible
The breakthrough solution is the idea that the
combinations of the maximally chopped blobs into
features in the unknown need not be the same as the
candidate characters. It does this without actually
features in the training data. During training, the
building the segmentation graph, but instead maintains
segments of a polygonal approximation [2] are used for
a hash table of visited states. The A* search proceeds
features, but in recognition, features of a small, fixed
by pulling candidate new states from a priority queue
length (in normalized units) are extracted from the
and evaluating them by classifying unclassified
outline and matched many-to-one against the clustered
combinations of fragments.
prototype features of the training data. In Fig. 6(c), the
It may be argued that this fully-chop-then-associate
short, thick lines are the features extracted from the
approach is at best inefficient, at worst liable to miss
unknown, and the thin, longer lines are the clustered
important chops, and that may well be the case. The
segments of the polygonal approximation that are used
advantage is that the chop-then-associate scheme
as prototypes. One prototype bridging the two pieces is
simplifies the data structures that would be required to
completely unmatched. Three features on one side and
maintain the full segmentation graph.
two on the other are unmatched, but, apart from those,
every prototype and every feature is well matched.
This example shows that this process of small features
matching large prototypes is easily able to cope with
recognition of damaged images. Its main problem is
that the computational cost of computing the distance
Fig. 5. An easily recognized word. between an unknown and a prototype is very high.

The features extracted from the unknown are thus 3- simply the word with the lowest total distance rating,
dimensional, (x, y position, angle), with typically 50- where each of the above categories is multiplied by a
| 100 features in a character, and the prototype features  |     |     |     | different constant.  |     |     |     |     |     |
| -------------------------------------------------------- | --- | --- | --- | -------------------- | --- | --- | --- | --- | --- |
are 4-dimensional (x, y, position, angle, length), with  Words  from  different  segmentations  may  have
typically 10-20 features in a prototype configuration.  different numbers of characters in them. It is hard to
|     |     |     |     | compare these words directly, even where a classifier  |     |     |     |     |     |
| --- | --- | --- | --- | ------------------------------------------------------ | --- | --- | --- | --- | --- |
5.2. Classification  claims to be producing probabilities, which Tesseract
|     |     |     |     | does  not.  | This  | problem  | is  solved  | in  Tesseract  | by  |
| --- | --- | --- | --- | ----------- | ----- | -------- | ----------- | -------------- | --- |
Classification proceeds as a two-step process. In the  generating  two  numbers  for  each  character
classification. The first, called the confidence, is minus
first step, a class pruner creates a shortlist of character
classes that the unknown might match. Each feature  the  normalized  distance  from  the  prototype.  This
fetches, from a coarsely quantized 3-dimensional look- enables it to be a “confidence” in the sense that greater
up table, a bit-vector of classes that it might match, and  numbers are better, but still a distance, as, the farther
the bit-vectors are summed over all the features. The  from zero, the greater the distance. The second output,
classes with the highest counts (after correcting for  called the rating, multiplies the normalized distance
expected number of features) become the short-list for  from the prototype by the total outline length in the
unknown character. Ratings for characters within a
the next step.
Each feature of the unknown looks up a bit vector  word  can  be  summed  meaningfully,  since  the  total
of prototypes of the given class that it might match,  outline length for all characters within a word is always
the same.
| and  then  | the  actual  similarity  | between    | them  is   |     |     |     |     |     |     |
| ---------- | ------------------------ | ---------- | ---------- | --- | --- | --- | --- | --- | --- |
| computed.  | Each  prototype          | character  | class  is  |     |     |     |     |     |     |
represented  by  a  logical  sum-of-product  expression  7. Adaptive Classifier
with each term called a configuration, so the distance

calculation  process  keeps  a  record  of  the  total  It has been suggested [11] and demonstrated [12]
similarity  evidence  of  each  feature  in  each  that  OCR  engines  can  benefit  from  the  use  of  an
configuration, as well as of each prototype. The best
adaptive classifier. Since the static classifier has to be
combined  distance,  which  is  calculated  from  the  good at generalizing to any kind of font, its ability to
summed feature and prototype evidences, is the best  discriminate between different characters or between
over all the stored configurations of the class.  characters and non-characters is weakened. A more
|     |     |     |     | font-sensitive adaptive classifier that is trained by the  |     |     |     |     |     |
| --- | --- | --- | --- | ---------------------------------------------------------- | --- | --- | --- | --- | --- |
5.3. Training Data  output of the static classifier is therefore commonly
|     |     |     |     | [13] used to obtain greater discrimination within each  |     |     |     |     |     |
| --- | --- | --- | --- | ------------------------------------------------------- | --- | --- | --- | --- | --- |
Since the classifier is able to recognize damaged  document, where the number of fonts is limited.
characters  easily,  the  classifier  was  not  trained  on  Tesseract does not employ a template classifier, but
damaged characters. In fact, the classifier was trained  uses  the  same  features  and  classifier  as  the  static
on a mere 20 samples of 94 characters from 8 fonts in a  classifier. The only significant difference between the
single size, but with 4 attributes (normal, bold, italic,  static classifier and the adaptive classifier, apart from
bold italic), making a total of 60160 training samples.  the training data, is that the adaptive classifier uses
This  is  a  significant  contrast  to  other  published  isotropic baseline/x-height normalization, whereas the
classifiers, such as the Calera classifier with more than  static classifier normalizes characters by the centroid
a million samples [9], and Baird’s 100-font classifier  (first moments) for position and second moments for
[10] with 1175000 training samples.   anisotropic size normalization.
|     |     |     |     | The baseline/x-height normalization makes it easier  |     |     |     |     |     |
| --- | --- | --- | --- | ---------------------------------------------------- | --- | --- | --- | --- | --- |
6. Linguistic Analysis  to distinguish upper and lower case characters as well
|     |     |     |     | as  improving immunity  |     |     | to  noise  specks.  | The  | main  |
| --- | --- | --- | --- | ----------------------- | --- | --- | ------------------- | ---- | ----- |

Tesseract  contains  relatively  little  linguistic  benefit of character moment normalization is removal
analysis. Whenever the word recognition module is  of font aspect ratio and some degree of font stroke
|     |     |     |     | width.  | It  also  | makes  | recognition  | of  sub  | and  |
| --- | --- | --- | --- | ------- | --------- | ------ | ------------ | -------- | ---- |
considering a new segmentation, the linguistic module
|     |     |     |     | superscripts  | simpler,  |     | but  requires  | an  additional  |     |
| --- | --- | --- | --- | ------------- | --------- | --- | -------------- | --------------- | --- |
(mis-named the permuter) chooses the best available
word string in each of the following categories: Top  classifier feature to distinguish some upper and lower
case characters. Fig. 7 shows an example of 3 letters in
| frequent  | word,  Top  dictionary  | word,  Top  | numeric  |                    |     |             |       |              |     |
| --------- | ----------------------- | ----------- | -------- | ------------------ | --- | ----------- | ----- | ------------ | --- |
|           |                         |             |          | baseline/x-height  |     | normalized  | form  | and  moment  |     |
word, Top UPPER case word, Top lower case word
| (with  optional  | initial  upper),  | Top  classifier  | choice  | normalized form.  |     |     |     |     |     |
| ---------------- | ----------------- | ---------------- | ------- | ----------------- | --- | --- | --- | --- | --- |
word. The final decision for a given segmentation is

and data, as well as Luc Vincent, Igor Krivokon, Dar-
Shyang Lee, and Thomas Kielbus for their comments
on the content of this paper.

11. References
Fig. 7. Baseline and moment normalized
|     |     | letters.  |     |     |     |     |     |     |     |     |
| --- | --- | --------- | --- | --- | --- | --- | --- | --- | --- | --- |
  [1] S.V. Rice, F.R. Jenkins, T.A. Nartker, The Fourth Annual
Test of OCR Accuracy, Technical Report 95-03, Information
8. Results
Science Research Institute, University of Nevada, Las Vegas,

July 1995.
Tesseract was included in the 4th UNLV annual test

[1] of OCR accuracy, as “HP Labs OCR,” but the code  [2] R.W. Smith, The Extraction and Recognition of Text from
has changed a lot since then, including conversion to  Multimedia Document Images, PhD Thesis, University of
Unicode and retraining. Table 1 compares results from  Bristol, November 1987.

a recent version of Tesseract (shown as 2.0) with the
|     |     |     |     |     | [3]  R.  Smith,  | “A  | Simple  | and  Efficient  Skew  | Detection  |     |
| --- | --- | --- | --- | --- | ---------------- | --- | ------- | --------------------- | ---------- | --- |
original 1995 results (shown as HP). All four 300 DPI
Algorithm via Text Row Accumulation”, Proc. of the 3rd Int.
binary test sets that were used in the 1995 test are
Conf. on Document Analysis and Recognition (Vol. 2), IEEE
shown, along with the number of errors (Errs), the
1995, pp. 1145-1148.
| percent  | error  rate  (%Err)  | and  the  | percent  | change  |     |     |     |     |     |     |
| -------- | -------------------- | --------- | -------- | ------- | --- | --- | --- | --- | --- | --- |

relative to the 1995 results (%Chg) for both character
[4] P.J. Rousseeuw, A.M. Leroy, Robust Regression and
errors and non-stopword errors. [1] More up-to-date  Outlier Detection, Wiley-IEEE, 2003.
| results are at http://code.google.com/p/tesseract-ocr.  |     |     |     |     |                                                          |     |     |     |     |     |
| ------------------------------------------------------- | --- | --- | --- | --- | -------------------------------------------------------- | --- | --- | --- | --- | --- |
|                                                         |     |     |     |     | [5] S.V. Rice, G. Nagy, T.A. Nartker, Optical Character  |     |     |     |     |     |
Recognition: An Illustrated Guide to the Frontier, Kluwer
Table 1. Results of Current and old Tesseract.
Academic Publishers, USA 1999, pp. 57-60.
|     | Character  |     | Word  |     |     |     |     |     |     |     |
| --- | ---------- | --- | ----- | --- | --- | --- | --- | --- | --- | --- |

| Ver  Set  | Errs  %Err  | %Chg  Errs  | %Err  | %Chg  |     |     |     |     |     |     |
| --------- | ----------- | ----------- | ----- | ----- | --- | --- | --- | --- | --- | --- |
[6] P.J. Schneider, “An Algorithm for Automatically Fitting
| HP  bus   | 5959  1.86  |   1293      | 4.27 |      |            |           |           |                      |       |     |
| --------- | ----------- | ----------- | ---- | ---- | ---------- | --------- | --------- | -------------------- | ----- | --- |
|           |             |             |      |      | Digitized  | Curves”,  | in  A.S.  | Glassner,  Graphics  | Gems  | I,  |
| 2.0  bus  | 6449  2.02  | 8.22  1295  | 4.28 | 0.15 |            |           |           |                      |       |     |
Morgan Kaufmann, 1990, pp. 612-626.
| HP  doe  | 36349  2.48  |   7042  | 5.13 |     |     |     |     |     |     |     |
| -------- | ------------ | ------- | ---- | --- | --- | --- | --- | --- | --- | --- |

| 2.0  doe  | 29921  2.04  | -17.68  6791  | 4.95 | -3.56 |            |            |            |              |        |     |
| --------- | ------------ | ------------- | ---- | ----- | ---------- | ---------- | ---------- | ------------ | ------ | --- |
|           |              |               |      |       | [7]  R.J.  | Shillman,  | Character  | Recognition  | Based  | on  |
| HP  mag   | 15043  2.26  |   3379        | 5.01 |       |            |            |            |              |        |     |
Phenomenological Attributes: Theory and Methods, PhD.
| 2.0  mag  | 14814  2.22  | -1.52  3133  | 4.64 | -7.28 |     |     |     |     |     |     |
| --------- | ------------ | ------------ | ---- | ----- | --- | --- | --- | --- | --- | --- |
Thesis, Massachusetts Institute of Technology. 1974.
| HP  news  | 6432  1.31  |   1502  | 3.06 |     |     |     |     |     |     |     |
| --------- | ----------- | ------- | ---- | --- | --- | --- | --- | --- | --- | --- |

| 2.0  news  | 7935  1.61  | 23.36  1284  | 2.62 | -14.51 |     |     |     |     |     |     |
| ---------- | ----------- | ------------ | ---- | ------ | --- | --- | --- | --- | --- | --- |
[8] B.A. Blesser, T.T. Kuklinski, R.J. Shillman, “Empirical
2.0  total  59119    -7.31  12503  -5.39 Tests  for  Feature  Selection  Based  on  a  Pscychological
  Theory of Character Recognition”, Pattern Recognition 8(2),
| 9. Conclusion and Further Work  |     |     |     |     | Elsevier, New York, 1976.  |     |     |     |     |     |
| ------------------------------- | --- | --- | --- | --- | -------------------------- | --- | --- | --- | --- | --- |

[9] M. Bokser, “Omnidocument Technologies”, Proc. IEEE
| After  | lying  dormant  | for  more  | than  10  | years,  |     |     |     |     |     |     |
| ------ | --------------- | ---------- | --------- | ------- | --- | --- | --- | --- | --- | --- |
80(7), IEEE, USA, Jul 1992, pp. 1066-1078.
| Tesseract  | is  now  behind  | the  leading  | commercial  |     |     |     |     |     |     |     |
| ---------- | ---------------- | ------------- | ----------- | --- | --- | --- | --- | --- | --- | --- |

engines in terms of its accuracy. Its key strength is  [10] H.S. Baird, R. Fossey, “A 100-Font Classifier”, Proc. of
probably  its  unusual  choice  of  features.  Its  key  the 1st Int. Conf. on Document Analysis and Recognition,
| weakness  | is  probably  | its  use  | of  a  polygonal  |     |     |     |     |     |     |     |
| --------- | ------------- | --------- | ----------------- | --- | --- | --- | --- | --- | --- | --- |
IEEE, 1991, pp 332-340.
| approximation as input to the classifier instead of the  |     |     |     |     |     |     |     |     |     |     |
| -------------------------------------------------------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
raw outlines.  [11] G. Nagy, “At the frontiers of OCR”, Proc. IEEE 80(7),
With  internationalization  done,  accuracy  could  IEEE, USA, Jul 1992, pp 1093-1100.

probably be improved significantly with the judicious
[12] G. Nagy, Y. Xu, “Automatic Prototype Extraction for
addition of a Hidden-Markov-Model-based character
Adaptive OCR”, Proc. of the 4th Int. Conf. on Document
n-gram model, and possibly an improved chopper.
Analysis and Recognition, IEEE, Aug 1997, pp 278-282.

10. Acknowledgements  [13] I. Marosi, “Industrial OCR approaches: architecture,
|     |     |     |     |     | algorithms  | and  | adaptation  | techniques”,  | Document  |     |
| --- | --- | --- | --- | --- | ----------- | ---- | ----------- | ------------- | --------- | --- |

Recognition and Retrieval XIV, SPIE Jan 2007,  6500-01.
The author would like to thank John Burns and Tom
| Nartker  | for  their  efforts  | in making  | Tesseract  | open  |     |     |     |     |     |     |
| -------- | -------------------- | ---------- | ---------- | ----- | --- | --- | --- | --- | --- | --- |
source, the ISRI group at UNLV for sharing their tools

Connectionist Temporal Classification: Labelling Unsegmented
Sequence Data with Recurrent Neural Networks
Alex Graves1 alex@idsia.ch
Santiago Fern´andez1 santiago@idsia.ch
Faustino Gomez1 tino@idsia.ch
Ju¨rgen Schmidhuber1,2 juergen@idsia.ch
1 Istituto Dalle Molle di Studi sull’Intelligenza Artificiale (IDSIA), Galleria 2, 6928 Manno-Lugano, Switzerland
2 Technische Universit¨at Mu¨nchen (TUM), Boltzmannstr. 3, 85748 Garching, Munich, Germany
Abstract belling. While these approaches have proved success-
ful for many problems, they have several drawbacks:
Many real-world sequence learning tasks re-
(1) they usually require a significant amount of task
quire the prediction of sequences of labels
specific knowledge, e.g. to design the state models for
from noisy, unsegmented input data. In
HMMs, or choose the input features for CRFs; (2)
speech recognition, for example, an acoustic
they require explicit (and often questionable) depen-
signal is transcribed into words or sub-word
dency assumptions to make inference tractable, e.g.
units. Recurrentneuralnetworks(RNNs)are
the assumption that observations are independent for
powerful sequence learners that would seem
HMMs;(3)forstandardHMMs,trainingisgenerative,
well suited to such tasks. However, because
even though sequence labelling is discriminative.
they require pre-segmented training data,
and post-processing to transform their out- Recurrentneuralnetworks(RNNs),ontheotherhand,
puts into label sequences, their applicability require no prior knowledge of the data, beyond the
hassofarbeenlimited. Thispaperpresentsa choice of input and output representation. They can
novel method for training RNNs to label un- be trained discriminatively, and their internal state
segmented sequences directly, thereby solv- provides a powerful, general mechanism for modelling
ing both problems. An experiment on the time series. In addition, they tend to be robust to
TIMIT speech corpus demonstrates its ad- temporal and spatial noise.
vantages over both a baseline HMM and a
So far, however, it has not been possible to apply
hybrid HMM-RNN.
RNNs directly to sequence labelling. The problem is
that the standard neural network objective functions
aredefinedseparatelyforeachpointinthetrainingse-
1. Introduction quence; in other words, RNNs can only be trained to
makeaseriesofindependentlabelclassifications. This
Labelling unsegmented sequence data is a ubiquitous
means that the training data must be pre-segmented,
problem in real-world sequence learning. It is partic-
and that the network outputs must be post-processed
ularly common in perceptual tasks (e.g. handwriting
to give the final label sequence.
recognition, speech recognition, gesture recognition)
where noisy, real-valued input streams are annotated At present, the most effective use of RNNs for se-
withstringsofdiscretelabels,suchaslettersorwords. quencelabellingistocombinethemwithHMMsinthe
so-called hybrid approach (Bourlard & Morgan, 1994;
Currently, graphical models such as hidden Markov
Bengio., 1999). Hybrid systems use HMMs to model
Models (HMMs; Rabiner, 1989), conditional random
the long-range sequential structure of the data, and
fields (CRFs; Lafferty et al., 2001) and their vari-
neural nets to provide localised classifications. The
ants, are the predominant framework for sequence la-
HMM component is able to automatically segment
the sequence during training, and to transform the
Appearing in Proceedings of the 23rd International Con-
ferenceonMachineLearning,Pittsburgh,PA,2006. Copy- network classifications into label sequences. However,
right 2006 by the author(s)/owner(s). as well as inheriting the aforementioned drawbacks of

Connectionist Temporal Classification
HMMs, hybrid systems do not exploit the full poten- 2.1. Label Error Rate
tial of RNNs for sequence modelling.
In this paper, we are interested in the following error
This paper presents a novel method for labelling se- measure: given a test set S0 ⊂D disjoint from S,
X×Z
quencedatawithRNNsthatremovestheneedforpre- define the label error rate (LER) of a temporal classi-
segmented training data and post-processed outputs, fier h as the normalised edit distance between its clas-
and models all aspects of the sequence within a single sifications and the targets on S0, i.e.
network architecture. The basic idea is to interpret
1 X
the network outputs as a probability distribution over LER(h,S0)= ED(h(x)) (1)
Z
allpossiblelabelsequences, conditionedonagivenin- (x,z)∈S0
put sequence. Given this distribution, an objective where Z is the total number of target labels in S0,
function can be derived that directly maximises the
and ED(p,q) is the edit distance between the two se-
probabilitiesofthecorrectlabellings. Sincetheobjec-
quencespandq—i.e.theminimumnumberofinser-
tivefunctionisdifferentiable,thenetworkcanthenbe
tions,substitutionsanddeletionsrequiredtochangep
trained with standard backpropagation through time
into q.
(Werbos, 1990).
This is a natural measure for tasks (such as speech or
In what follows, we refer to the task of labelling un-
handwritingrecognition)wheretheaimistominimise
segmented data sequences as temporal classification
the rate of transcription mistakes.
(Kadous, 2002), and to our use of RNNs for this pur-
pose as connectionist temporal classification (CTC).
3. ConnectionistTemporalClassification
By contrast, we refer to the independent labelling of
each time-step, or frame, of the input sequence as
This section describes the output representation that
framewise classification.
allowsarecurrentneuralnetworktobeusedforCTC.
Thenextsectionprovidesthemathematicalformalism The crucial step is to transform the network outputs
for temporal classification, and defines the error mea- into a conditional probability distribution over label
sureusedinthispaper. Section3describestheoutput sequences. The network can then be used a classifier
representationthatallowsRNNstobeusedastempo- by selecting the most probable labelling for a given
ral classifiers. Section 4 explains how CTC networks input sequence.
canbetrained. Section5comparesCTCtohybridand
HMMsystemsontheTIMITspeechcorpus. Section6 3.1. From Network Outputs to Labellings
discussessomekeydifferencesbetweenCTCandother
A CTC network has a softmax output layer (Bridle,
temporal classifiers, giving directions for future work,
1990) with one more unit than there are labels in L.
and the paper concludes with section 7.
Theactivationsofthefirst|L|unitsareinterpretedas
theprobabilitiesofobservingthecorrespondinglabels
2. Temporal Classification at particular times. The activation of the extra unit
is the probability of observing a ‘blank’, or no label.
LetS beasetoftrainingexamplesdrawnfromafixed
Together, these outputs define the probabilities of all
distribution D . The input space X = (Rm)∗ is
X×Z possible ways of aligning all possible label sequences
the set of all sequences of m dimensional real val-
with the input sequence. The total probability of any
ued vectors. The target space Z = L∗ is the set
one label sequence can then be found by summing the
of all sequences over the (finite) alphabet L of la-
probabilities of its different alignments.
bels. In general, we refer to elements of L∗ as label
sequences or labellings. Each example in S consists More formally, for an input sequence x of length T,
of a pair of sequences (x,z). The target sequence define a recurrent neural network with m inputs, n
z = (z ,z ,...,z ) is at most as long as the input outputsandweightvectorwasacontinuousmapN :
1 2 U w
sequence x = (x ,x ,...,x ), i.e. U ≤ T. Since the (Rm)T 7→ (Rn)T. Let y = N (x) be the sequence of
1 2 T w
input and target sequences are not generally the same network outputs, and denote by yt the activation of
k
length, there is no a priori way of aligning them. output unit k at time t. Then yt is interpreted as the
k
probabilityofobservinglabelkattimet,whichdefines
The aim is to use S to train a temporal classifier a distribution over the set L0T of length T sequences
h : X 7→ Z to classify previously unseen input se-
over the alphabet L0 =L∪{blank}:
quences in a way that minimises some task specific
error measure. T
p(π|x)= Y yt , ∀π ∈L0T . (2)
πt
t=1

|     |     |     |     |     | Connectionist | Temporal | Classification |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | ------------- | -------- | -------------- | --- | --- | --- | --- | --- | --- |
Waveform
1
ytilibaborp lebal
Framewise
0
1
CTC
0
|     |     | dh  | ax  |     | s   |     | aw  |     | n   | d ix | v   |     |     |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | ---- | --- | --- | --- |
dcl
|     |     | "   | the " |     |     | "  sound | "   |     |     | "  of | "   |     |     |
| --- | --- | --- | ----- | --- | --- | -------- | --- | --- | --- | ----- | --- | --- | --- |
Figure 1. Framewise and CTC networks classifying a speech signal. Theshadedlinesaretheoutputactivations,
corresponding to the probabilities of observing phonemes at particular times. The CTC network predicts only the
sequence of phonemes (typically as a series of spikes, separated by ‘blanks’, or null predictions), while the framewise
network attempts to align them with the manual segmentation (vertical lines). The framewise network receives an error
for misaligning the segment boundaries, even if it predicts the correct phoneme (e.g. ‘dh’). When one phoneme always
occurs beside another (e.g. the closure ‘dcl’ with the stop ‘d’), CTC tends to predict them together in a double spike.
The choice of labelling can be read directly from the CTC outputs (follow the spikes), whereas the predictions of the
| framewise | network | must | be post-processed |     | before | use. |     |     |     |     |     |     |     |
| --------- | ------- | ---- | ----------------- | --- | ------ | ---- | --- | --- | --- | --- | --- | --- | --- |
Fromnowon,werefertotheelementsofL0T
|     |     |     |     |     |     | aspaths, | UsingtheterminologyofHMMs,werefertothetaskof |     |     |     |     |     |     |
| --- | --- | --- | --- | --- | --- | -------- | -------------------------------------------- | --- | --- | --- | --- | --- | --- |
and denote them π. findingthislabellingasdecoding. Unfortunately,wedo
notknowofageneral,tractabledecodingalgorithmfor
Implicitin(2)istheassumptionthatthenetworkout-
|                                    |           |       |     |               |               |     | our system. |      | However | the following |           | two approximate |     |
| ---------------------------------- | --------- | ----- | --- | ------------- | ------------- | --- | ----------- | ---- | ------- | ------------- | --------- | --------------- | --- |
| puts at                            | different | times | are | conditionally | independent,  |     |             |      |         |               |           |                 |     |
|                                    |           |       |     |               |               |     | methods     | give | good    | results in    | practice. |                 |     |
| giventheinternalstateofthenetwork. |           |       |     |               | Thisisensured |     |             |      |         |               |           |                 |     |
by requiring that no feedback connections exist from The firstmethod(best pathdecoding)is basedonthe
the output layer to itself or the network. assumption that the most probable path will corre-
|                    |      |       |                              |               |     |       | spond to | the | most probable |     | labelling: |     |     |
| ------------------ | ---- | ----- | ---------------------------- | ------------- | --- | ----- | -------- | --- | ------------- | --- | ---------- | --- | --- |
| The next           | step | is to | define                       | a many-to-one |     | map B | :        |     |               |     |            |     |     |
| L0T 7→L≤T,whereL≤T |      |       | isthesetofpossiblelabellings |               |     |       |          |     | h(x)≈B(π∗)    |     |            |     |     |
(4)
| (i.e.thesetofsequencesoflengthlessthanorequalto |              |     |                |     |        |            |     |     |       | π∗             |      |     |     |
| ----------------------------------------------- | ------------ | --- | -------------- | --- | ------ | ---------- | --- | --- | ----- | -------------- | ---- | --- | --- |
|                                                 |              |     |                |     |        |            |     |     | where | =argmaxp(π|x). |      |     |     |
| T over                                          | the original |     | label alphabet |     | L). We | do this by |     |     |       |                | π∈Nt |     |     |
simply removing all blanks and repeated labels from Best path decoding is trivial to compute, since π∗ is
| the paths    | (e.g. | B(a−ab−)    |     | = B(−aa−−abb) |     | = aab).     |                  |               |         |        |        |            |            |
| ------------ | ----- | ----------- | --- | ------------- | --- | ----------- | ---------------- | ------------- | ------- | ------ | ------ | ---------- | ---------- |
|              |       |             |     |               |     |             | just the         | concatenation |         | of the | most   | active     | outputs at |
| Intuitively, | this  | corresponds |     | to outputting |     | a new label |                  |               |         |        |        |            |            |
|              |       |             |     |               |     |             | every time-step. |               | However | it     | is not | guaranteed | to find    |
when the network switches from predicting no label the most probable labelling.
| to predicting                        |        | a label, | or from     | predicting  |     | one label to |            |        |              |         |                      |     |           |
| ------------------------------------ | ------ | -------- | ----------- | ----------- | --- | ------------ | ---------- | ------ | ------------ | ------- | -------------------- | --- | --------- |
|                                      |        |          |             |             |     |              | The second | method |              | (prefix | search decoding)     |     | relies on |
| another(c.f.theCTCoutputsinfigure1). |        |          |             |             |     | Finally,we   |            |        |              |         |                      |     |           |
|                                      |        |          |             |             |     |              | the fact   | that,  | by modifying |         | the forward-backward |     | al-       |
| use B to                             | define | the      | conditional | probability |     | of a given   |            |        |              |         |                      |     |           |
labelling l∈L≤T as the sum of the probabilities of all gorithm of section 4.1, we can efficiently calculate the
|           |               |     |     |     |     |     | probabilities |     | of successive | extensions |     | of labelling | pre- |
| --------- | ------------- | --- | --- | --- | --- | --- | ------------- | --- | ------------- | ---------- | --- | ------------ | ---- |
| the paths | corresponding |     | to  | it: |     |     |               |     |               |            |     |              |      |
|           |               |     |     |     |     |     | fixes (figure | 2). |               |            |     |              |      |
X
p(l|x)= p(π|x). (3) Givenenoughtime,prefixsearchdecodingalwaysfinds
|     |     |     |     |     |     |     | the most | probable |     | labelling. | However, | the | maximum |
| --- | --- | --- | --- | --- | --- | --- | -------- | -------- | --- | ---------- | -------- | --- | ------- |
π∈B−1(l)
numberofprefixesitmustexpandgrowsexponentially
|                   |     |     |                |     |     |     | with the | input           | sequence | length. | If     | the output | distri- |
| ----------------- | --- | --- | -------------- | --- | --- | --- | -------- | --------------- | -------- | ------- | ------ | ---------- | ------- |
| 3.2. Constructing |     |     | the Classifier |     |     |     |          |                 |          |         |        |            |         |
|                   |     |     |                |     |     |     | bution   | is sufficiently |          | peaked  | around | the mode,  | it will |
Given the above formulation, the output of the classi- nonetheless finish in reasonable time. For the exper-
fiershouldbethemostprobablelabellingfortheinput iment in this paper though, a further heuristic was
| sequence: |     |     |     |     |     |     | required | to make | its | application | feasible. |     |     |
| --------- | --- | --- | --- | --- | --- | --- | -------- | ------- | --- | ----------- | --------- | --- | --- |
h(x)=arg max p(l|x). Observing that the outputs of a trained CTC network
l∈L≤T

Connectionist Temporal Classification
inuseforneuralnetworks(LeCunetal.,1998;Schrau-
dolph, 2002).
Webeginwithanalgorithmrequiredforthemaximum
likelihood function.
4.1. The CTC Forward-Backward Algorithm
We require an efficient way of calculating the condi-
tional probabilities p(l|x) of individual labellings. At
first sight (3) suggests this will be problematic: the
sumisoverallpathscorrespondingtoagivenlabelling,
and in general there are very many of these.
Fortunately the problem can be solved with a dy-
namicprogrammingalgorithm,similartotheforward-
Figure 2. Prefix search decoding on the label alpha-
backward algorithm for HMMs (Rabiner, 1989). The
bet X,Y.Eachnodeeitherends(‘e’)orextendstheprefix
at its parent node. The number above an extending node key idea is that the sum over paths corresponding to
isthetotalprobabilityofalllabellingsbeginningwiththat a labelling can be broken down into an iterative sum
prefix. Thenumberaboveanendnodeistheprobabilityof over paths corresponding to prefixes of that labelling.
thesinglelabellingendingatitsparent. Ateveryiteration The iterations can then be efficiently computed with
the extensions of the most probable remaining prefix are recursive forward and backward variables.
explored. Search ends when a single labelling (here ‘XY’)
is more probable than any remaining prefix. For some sequence q of length r, denote by q 1:p and
q its first and last p symbols respectively. Then
r−p:r
for a labelling l, define the forward variable α (s) to
t
tend to form a series of spikes separated by strongly be the total probability of l 1:s at time t. i.e.
predicted blanks (figure 1), we divide the output se-
t
quence into sections that are very likely to begin and α (s)d=ef X Y yt0 . (5)
end with a blank. We do this by choosing boundary
t π t0
π∈NT: t0=1
pointswheretheprobabilityofobservingablanklabel B(π1:t)=l1:s
is above a certain threshold. We then calculate the
Aswewillsee,α (s)canbecalculatedrecursivelyfrom
t
most probable labelling for each section individually
α (s) and α (s−1).
t−1 t−1
and concatenate these to get the final classification.
To allow for blanks in the output paths, we consider
Inpractice,prefixsearchworkswellwiththisheuristic, a modified label sequence l0, with blanks added to the
and generally outperforms best path decoding. How-
beginningandtheendandinsertedbetweeneverypair
ever it does fail in some cases, e.g. if the same label is of labels. The length of l0 is therefore 2|l|+1. In cal-
predicted weakly on both sides of a section boundary. culating the probabilities of prefixes of l0 we allow all
transitions between blank and non-blank labels, and
4. Training the Network also those between any pair of distinct non-blank la-
bels. We allow all prefixes to start with either a blank
Sofarwehavedescribedanoutputrepresentationthat
(b) or the first symbol in l (l ).
1
allows RNNs to be used for CTC. We now derive an
objectivefunctionfortrainingCTCnetworkswithgra- This gives us the following rules for initialisation
dient descent.
α (1)=y1
1 b
The objective function is derived from the principle of α (2)=y1
maximumlikelihood. Thatis,minimisingitmaximises
1 l1
α (s)=0, ∀s>2
the log likelihoods of the target labellings. Note that 1
thisisthesameprincipleunderlyingthestandardneu- and recursion
ral network objective functions (Bishop, 1995). Given (
α¯ (s)yt if l0 =b or l0 =l0
t s h p e ect ob to je t c h t e iv n e et f w un o c r t k io o n u , tp a u n t d s,t it h s e d w e e r i i g v h a t ti g v r e a s di w en it t h sc r a e n - α t (s)= (cid:0) α¯ t t (s) l + 0 s α t−1 (s−2) s (cid:1) y l t 0 ot s h − e 2 rwise s
s
be calculated with standard backpropagation through (6)
time. The network can then be trained with any of where
the gradient-based optimisation algorithms currently α¯ (s)d=efα (s)+α (s−1). (7)
t t−1 t−1

Connectionist Temporal Classification
ing this is to rescale the forward and backward vari-
ables (Rabiner, 1989). If we define
C d=efX α (s), αˆ (s)d=ef α t (s)
t t t C
t
s
and substitute α for αˆ on the RHS of (6) and (7), the
forward variables will remain in computational range.
Similarly, for the backward variables we define
D d=efX β (s), βˆ(s)d=ef β t (s)
t t t D
t
s
and substitute β for βˆ on the RHS of (10) and (11).
Figure 3. illustration of the forward backward algo-
rithm applied to the labelling ‘CAT’. Black circles To evaluate the maximum likelihood error, we need
representlabels,andwhitecirclesrepresentblanks. Arrows the natural logs of the target labelling probabilities.
signify allowed transitions. Forward variables are updated
With the rescaled variables these have a particularly
in the direction of the arrows, and backward variables are
simple form:
updated against them.
T
X
ln(p(l|x))= ln(C )
t
Note that α t (s) = 0 ∀s < |l0|−2(T −t)−1, because t=1
thesevariablescorrespondtostatesforwhichthereare
not enough time-steps left to complete the sequence 4.2. Maximum Likelihood Training
(the unconnected circles in the top right of figure 3).
The aim of maximum likelihood training is to simul-
Also α (s)=0 ∀s<1.
t taneouslymaximisethelogprobabilitiesofallthecor-
The probability of l is then the sum of the total prob- rectclassificationsinthetrainingset. Inourcase,this
abilities of l0 with and without the final blank at time means minimising the following objective function:
T. OML(S,N )=− X ln (cid:0) p(z|x) (cid:1) (12)
p(l|x)=α (|l0|)+α (|l0|−1). (8) w
T T
(x,z)∈S
Similarly, the backward variables β (s) are defined as
t Totrainthenetworkwithgradientdescent,weneedto
the total probability of l at time t.
s:|l| differentiate(12)withrespecttothenetworkoutputs.
Since the training examples are independent we can
T
β (s)d=ef X Y yt0 (9) consider them separately:
t
π∈NT: t0=t
π t0
∂OML({(x,z)},N w ) =− ∂ln(p(z|x)) (13)
B(πt:T)=ls:|l| ∂yt ∂yt
k k
We now show how the algorithm of section 4.1 can be
β (|l0|)=yT used to calculate (13).
T b
β (|l0|−1)=yT The key point is that, for a labelling l, the product of
T l|l|
the forward and backward variables at a given s and
β (s)=0, ∀s<|l0|−1
T t is the probability of all the paths corresponding to l
thatgothroughthesymbolsattimet. Moreprecisely,
(
β t (s)= β (cid:0) ¯ β t ¯ (s (s )y ) l t + 0 s β (s+ if 2 l ) 0 s (cid:1) y = t b or ot l h 0 s+ er 2 w = ise l0 s from (5) and (9) we have:
t t+1 l0 s (10) α (s)β (s)= X yt Y T yt .
where
t t l0
s
πt
π∈B−1(l): t=1
β¯
t
(s)d=efβ
t+1
(s)+β
t+1
(s+1). (11) πt=l0
s
Note that β (s) = 0 ∀s > 2t (the unconnected circles Rearranging and substituting in from (2) gives
t
in the bottom left of figure 3) and ∀s>|l0|.
α t (s)β t (s) = X p(π|x).
In practice, the above recursions will soon lead to un- yt
l0 s π∈B−1(l):
derflows on any digital computer. One way of avoid-
πt=l0
s

Connectionist Temporal Classification
From(3)wecanseethatthisistheportionofthetotal
probability p(l|x) due to those paths going through l0
s (a)
at time t. For any t, we can therefore sum over all s
to get:
|l0|
p(l|x)=
Xα
t
(s)β
t
(s)
. (14)
yt (b)
s=1 l0 s
To differentiate this with respect to yt, we need only
k
consider those paths going through label k at time
t. Noting that the same label (or blank) may be (c)
repeated several times for a single labelling l, we
define the set of positions where label k occurs as
output error
lab(l,k) = {s : l0 = k}, which may be empty.
s
We then differentiate (14) to get:
Figure 4. EvolutionoftheCTCErrorSignalDuring
∂p(l|x) 1 X Training. The left column shows the output activations
= α (s)β (s). (15)
∂yt yt2 t t for the same sequence at various stages of training (the
k k s∈lab(l,k) dashed line is the ‘blank’ unit); the right column shows
the corresponding error signals. Errors above the horizon-
Observing that
talaxisacttoincreasethecorrespondingoutputactivation
andthosebelowacttodecreaseit. (a)Initiallythenetwork
∂ln(p(l|x)) 1 ∂p(l|x)
= has small random weights, and the error is determined by
∂yt p(l|x) ∂yt
k k the target sequence only. (b) The network begins to make
predictions and the error localises around them. (c) The
we can set l=z and substitute (8) and (15) into (13)
network strongly predicts the correct labelling and the er-
to differentiate the objective function.
ror virtually disappears.
Finally, to backpropagate the gradient through the
softmax layer, we need the objective function deriva-
tives with respect to the unnormalised outputs ut.
k of Long Short-Term Memory (LSTM; Hochreiter &
If the rescaling of section 4.1 is used, we have: Schmidhuber, 1997) to bridge long time lags with
the access of bidirectional RNNs (BRNNs; Schuster
∂OML({(x,z)},N w ) =yt − 1 X αˆ (s)βˆ(s) & Paliwal, 1997) to past and future context. We
∂ut k k y k tZ t s∈lab(z,k) t t stress that any other architecture could have been
(16) used instead. We chose BLSTM because our exper-
where iments with standard BRNNs and unidirectional net-
Z d=efX |l0| αˆ t (s)βˆ t (s) . works gave worse results on the same task.
t yt
s=1 l0 s 5.1. Data
Eqn (16) is the ‘error signal’ received by the network
TIMITcontainrecordingsofpromptedEnglishspeech,
during training (figure 4).
accompanied by manually segmented phonetic tran-
scripts. It has a lexicon of 61 distinct phonemes, and
5. Experiments
comes divided into training and test sets containing
4620 and 1680 utterances respectively. 5% (184) of
We compared the performance of CTC with that of
the training utterances were chosen at random and
both an HMM and an HMM-RNN hybrid on a real-
used as a validation set for early stopping in the hy-
world temporal classification problem: phonetic la-
brid and CTC experiments. The audio data was pre-
belling on the TIMIT speech corpus. More precisely,
processed into 10ms frames, overlapped by 5ms, us-
the task was to annotate the utterances in the TIMIT
ing12Mel-FrequencyCepstrumCoefficients(MFCCs)
testsetwiththephonemesequencesthatgavethelow-
from 26 filter-bank channels. The log-energy was also
est possible label error rate (as defined in section 2.1).
included, along with the first derivatives of all coeffi-
To make the comparison fair, the CTC and hybrid cients, giving a vector of 26 coefficients per frame in
networks used the same RNN architecture: bidirec- total. The coefficients were individually normalisedto
tional Long Short-Term Memory (BLSTM; Graves & have mean 0 and standard deviation 1 over the train-
Schmidhuber, 2005). BLSTM combines the ability ing set.

|                   |     |     |       |     | Connectionist | Temporal | Classification |       |       |      |       |           |     |
| ----------------- | --- | --- | ----- | --- | ------------- | -------- | -------------- | ----- | ----- | ---- | ----- | --------- | --- |
| 5.2. Experimental |     |     | Setup |     |               |          |                |       |       |      |       |           |     |
|                   |     |     |       |     |               |          | Table 1.       | Label | Error | Rate | (LER) | on TIMIT. | CTC |
andhybridresultsaremeansover5runs,±standarderror.
| The CTC | network | used | an  | extended | BLSTM | archi- |     |     |     |     |     |     |     |
| ------- | ------- | ---- | --- | -------- | ----- | ------ | --- | --- | --- | --- | --- | --- | --- |
tecture with peepholes and forget gates (Gers et al., All differences were significant (p<0.01), except between
2002),100blocksineachoftheforwardandbackward weighted error BLSTM/HMM and CTC (best path).
| hidden       | layers, hyperbolic |        | tangent    |                 | for the    | input and  |                     |       |                 |     |     |         |       |
| ------------ | ------------------ | ------ | ---------- | --------------- | ---------- | ---------- | ------------------- | ----- | --------------- | --- | --- | ------- | ----- |
|              |                    |        |            |                 |            |            | System              |       |                 |     |     | LER     |       |
| output       | cell activation    |        | functions  | and             | a logistic | sigmoid    |                     |       |                 |     |     |         |       |
|              |                    |        |            |                 |            |            | Context-independent |       |                 | HMM |     | 38.85%  |       |
| in the range | [0,1]              | for    | the gates. |                 |            |            |                     |       |                 |     |     |         |       |
|              |                    |        |            |                 |            |            | Context-dependent   |       |                 | HMM |     | 35.21%  |       |
|              |                    |        |            |                 |            |            | BLSTM/HMM           |       |                 |     |     | 33.84 ± | 0.06% |
| The hidden   | layers             | were   | fully      | connected       | to         | themselves |                     |       |                 |     |     |         |       |
|              |                    |        |            |                 |            |            | Weighted            |       | error BLSTM/HMM |     |     | 31.57 ± | 0.06% |
| and the      | output             | layer, | and        | fully connected |            | from the   |                     |       |                 |     |     |         |       |
|              |                    |        |            |                 |            |            | CTC                 | (best | path)           |     |     | 31.47 ± | 0.21% |
input layer. The input layer was size 26, the soft- CTC (prefix search) 30.51 ± 0.19%
| max output | layer   | size | 62 (61    | phoneme | categories | plus        |     |     |     |     |     |     |     |
| ---------- | ------- | ---- | --------- | ------- | ---------- | ----------- | --- | --- | --- | --- | --- | --- | --- |
| the blank  | label), | and  | the total | number  | of         | weights was |     |     |     |     |     |     |     |
114,662.
|          |          |         |          |         |      |             | (no blank | label).     | The | noise          | and learning | rate      | were set |
| -------- | -------- | ------- | -------- | ------- | ---- | ----------- | --------- | ----------- | --- | -------------- | ------------ | --------- | -------- |
| Training | was      | carried | out      | with    | back | propagation |           |             |     |                |              |           |          |
|          |          |         |          |         |      |             | for the   | two systems |     | independently, |              | following | a rough  |
| through  | time and | online  | gradient | descent |      | (weight up- |           |             |     |                |              |           |          |
dates after every training example), using a learning search in parameter space. The hybrid network had
|                  |          |            |            |          |               |              | a total     | of 114,461  | weights, |     | to which     | the HMM    | added        |
| ---------------- | -------- | ---------- | ---------- | -------- | ------------- | ------------ | ----------- | ----------- | -------- | --- | ------------ | ---------- | ------------ |
| rate of          | 10−4 and | a momentum |            | of 0.9.  | Network       | activa-      |             |             |          |     |              |            |              |
|                  |          |            |            |          |               |              | 183 further | parameters. |          | For | the weighted |            | error exper- |
| tions were       | reset    | to 0 at    | the        | start of | each example. | For          |             |             |          |     |              |            |              |
|                  |          |            |            |          |               |              | iment,      | the error   | signal   | was | scaled to    | give equal | weight       |
| prefix search    | decoding |            | (section   | 3.2)     | the blank     | proba-       |             |             |          |     |              |            |              |
|                  |          |            |            |          |               |              | to long     | and short   | phonemes |     | (Robinson,   | 1991).     |              |
| bility threshold |          | was set    | at 99.99%. |          | The           | weights were |             |             |          |     |              |            |              |
initialisedwithaflatrandomdistributionintherange
|               |                                      |     |          |           |     |               | 5.3. Experimental |     |       | Results |            |        |        |
| ------------- | ------------------------------------ | --- | -------- | --------- | --- | ------------- | ----------------- | --- | ----- | ------- | ---------- | ------ | ------ |
| [−0.1,0.1].   | Duringtraining,Gaussiannoisewasadded |     |          |           |     |               |                   |     |       |         |            |        |        |
| to the inputs | with                                 | a   | standard | deviation |     | of 0.6 to im- |                   |     |       |         |            |        |        |
|               |                                      |     |          |           |     |               | The results       | in  | table | 1 show  | that, with | prefix | search |
prove generalisation. decoding, CTC outperformed both a baseline HMM
The baseline HMM and hybrid systems were imple- recogniser and an HMM-RNN hybrid with the same
|        |               |             |         |        |          |          | RNN architecture. |       | They        | also | show      | that prefix | search    |
| ------ | ------------- | ----------- | ------- | ------ | -------- | -------- | ----------------- | ----- | ----------- | ---- | --------- | ----------- | --------- |
| mented | as in (Graves |             | et al., | 2005). | Briefly, | baseline |                   |       |             |      |           |             |           |
|        |               |             |         |        |          |          | gave a            | small | improvement |      | over best | path        | decoding. |
| HMMs   | with context  | independent |         | and    | context  | depen-   |                   |       |             |      |           |             |           |
dentthree-statesleft-to-rightmodelsweretrainedand
Notethatthebesthybridresultswereachievedwitha
testedusingtheHTKToolkit1.
Observationprobabil- weighted error signal. Such heuristics are unnecessary
| ities were  | modelled | by        | a mixture | of               | Gaussians. | Both    |              |     |               |     |          |         |             |
| ----------- | -------- | --------- | --------- | ---------------- | ---------- | ------- | ------------ | --- | ------------- | --- | -------- | ------- | ----------- |
|             |          |           |           |                  |            |         | for CTC,     | as  | its objective |     | function | depends | only on     |
| the number  | of       | Gaussians | and       | the              | insertion  | penalty |              |     |               |     |          |         |             |
|             |          |           |           |                  |            |         | the sequence |     | of labels,    | and | not on   | their   | duration or |
| were chosen | to       | obtain    | the       | best performance |            | on the  |              |     |               |     |          |         |             |
segmentation.
| task. Neither | linguistic |     | information |     | nor | probabilities |             |     |           |        |     |                |     |
| ------------- | ---------- | --- | ----------- | --- | --- | ------------- | ----------- | --- | --------- | ------ | --- | -------------- | --- |
|               |            |     |             |     |     |               | Input noise | had | a greater | impact | on  | generalisation | for |
ofpartialphonesequenceswereincludedinthesystem.
There were more than 900,000 parameters in total. CTC than the hybrid system, and a higher level of
|     |     |     |     |     |     |     | noise was | found | to be | optimal | for CTC. |     |     |
| --- | --- | --- | --- | --- | --- | --- | --------- | ----- | ----- | ------- | -------- | --- | --- |
ThehybridsystemcomprisedanHMMandaBLSTM
| network,                  | and was | trained       | using | Viterbi-based            |               | forced- |               |            |         |        |                |       |             |
| ------------------------- | ------- | ------------- | ----- | ------------------------ | ------------- | ------- | ------------- | ---------- | ------- | ------ | -------------- | ----- | ----------- |
|                           |         |               |       |                          |               |         | 6. Discussion |            | and     | Future | Work           |       |             |
| alignment(Robinson,1994). |         |               |       | Initialestimationoftran- |               |         |               |            |         |        |                |       |             |
| sition and                | prior   | probabilities |       | of the                   | one-state     | 61 mod- |               |            |         |        |                |       |             |
|                           |         |               |       |                          |               |         | A key         | difference | between |        | CTC and        | other | temporal    |
| els was                   | carried | out using     | the   | correct                  | transcription | for     |               |            |         |        |                |       |             |
|                           |         |               |       |                          |               |         | classifiers   | is that    | CTC     | does   | not explicitly |       | segment its |
the training set. Network output probabilities were input sequences. This has several benefits, such as re-
| divided | by prior | probabilities |     | to obtain | likelihoods | for |        |          |     |        |            |           |       |
| ------- | -------- | ------------- | --- | --------- | ----------- | --- | ------ | -------- | --- | ------ | ---------- | --------- | ----- |
|         |          |               |     |           |             |     | moving | the need | to  | locate | inherently | ambiguous | label |
theHMM.Theinsertionpenaltywaschosentoobtain
|     |     |     |     |     |     |     | boundaries | (e.g. | in speech |     | or handwriting), |     | and allow- |
| --- | --- | --- | --- | --- | --- | --- | ---------- | ----- | --------- | --- | ---------------- | --- | ---------- |
the best performance on the task. inglabelpredictionstobegroupedtogetherifitproves
TheBLSTMarchitectureandparameterswereidenti- useful(e.g.ifseverallabelscommonlyoccurtogether).
Inanycase,determiningthesegmentationisawasteof
| cal to those | used | for | CTC, | with the | following | excep- |     |     |     |     |     |     |     |
| ------------ | ---- | --- | ---- | -------- | --------- | ------ | --- | --- | --- | --- | --- | --- | --- |
tions: (1)thelearningrateforthehybridnetworkwas modelling effort if only the label sequence is required.
| 10−5; (2) | the injected |       | noise | had | standard      | deviation |           |           |              |              |             |       |               |
| --------- | ------------ | ----- | ----- | --- | ------------- | --------- | --------- | --------- | ------------ | ------------ | ----------- | ----- | ------------- |
|           |              |       |       |     |               |           | For tasks | where     | segmentation |              | is required |       | (e.g. protein |
| 0.5; (3)  | the output   | layer | had   | 61  | units instead | of 62     |           |           |              |              |             |       |               |
|           |              |       |       |     |               |           | secondary | structure |              | prediction), | it          | would | seem prob-    |
lematictouseCTC.However,ascanbeseenfromfig-
1http://htk.eng.cam.ac.uk/
|     |     |     |     |     |     |     | ure 1, CTC | naturally |     | tends | to align | each | label predic- |
| --- | --- | --- | --- | --- | --- | --- | ---------- | --------- | --- | ----- | -------- | ---- | ------------- |

Connectionist Temporal Classification
tionwiththecorrespondingpartofthesequence. This lationships to statistical pattern recognition. In
shouldmakeitsuitablefortaskslikekeywordspotting, F.SoulieandJ.Herault(Eds.),Neurocomputing: Al-
where approximate segmentation is sufficient. gorithms, architectures and applications, 227–236.
Springer-Verlag.
Another distinctive feature of CTC is that it does
not explicitly model inter-label dependencies. This is Gers, F., Schraudolph, N., & Schmidhuber, J. (2002).
in contrast to graphical models, where the labels are Learning precise timing with LSTM recurrent net-
typically assumed to form a kth order Markov chain. works. Journal of Machine Learning Research, 3,
Nonetheless,CTCimplicitly modelsinter-labeldepen- 115–143.
dencies,e.g.bypredictinglabelsthatcommonlyoccur Graves, A., Fern´andez, S., & Schmidhuber, J.
together as a double spike (see figure 1). (2005). Bidirectional LSTM networks for improved
phoneme classification and recognition. Proceedings
One very general way of dealing with structured data
of the 2005 International Conference on Artificial
wouldbeahierarchyoftemporalclassifiers,wherethe
Neural Networks. Warsaw, Poland.
labellings at one level (e.g. letters) become inputs for
the labellings at the next (e.g. words). Preliminary Graves, A., & Schmidhuber, J. (2005). Framewise
experiments with hierarchical CTC have been encour- phonemeclassificationwithbidirectionalLSTMand
aging, and we intend to pursue this direction further. other neural network architectures. Neural Net-
works, 18, 602–610.
Good generalisation is always difficult with maximum
Hochreiter,S.,&Schmidhuber,J.(1997). LongShort-
likelihood training, but appears to be particularly so
Term Memory. Neural Computation, 9, 1735–1780.
for CTC. In the future, we will continue to explore
methods to reduce overfitting, such as weight decay, Kadous, M. W. (2002). Temporal classification: Ex-
boosting and margin maximisation. tending the classification paradigm to multivariate
time series. Doctoral dissertation, School of Com-
puter Science & Engineering, University of New
7. Conclusions
South Wales.
We have introduced a novel, general method for tem- Lafferty,J.,McCallum,A.,&Pereira,F.(2001). Con-
poral classification with RNNs. Our method fits nat- ditionalrandomfields: Probabilisticmodelsforseg-
urally into the existing framework of neural network menting and labeling sequence data. Proc. 18th In-
classifiers, and is derived from the same probabilis- ternational Conf. on Machine Learning (pp. 282–
tic principles. It obviates the need for pre-segmented 289). Morgan Kaufmann, San Francisco, CA.
data,andallowsthenetworktobetraineddirectlyfor
LeCun, Y., Bottou, L., Orr, G., & Muller, K. (1998).
sequence labelling. Moreover, without requiring any
Efficient backprop. Neural Networks: Tricks of the
task-specific knowledge, it has outperformed both an
trade. Springer.
HMMandanHMM-RNNhybridonareal-worldtem-
Rabiner, L. R. (1989). A tutorial on hidden markov
poral classification problem.
models and selected applications in speech recogni-
tion. Proc. IEEE (pp. 257–286). IEEE.
Acknowledgements
Robinson, A. J. (1991). Several improvements
We thank Marcus Hutter for useful mathematical dis- to a recurrent error propagation network phone
cussions. This research was funded by SNF grants recognition system (Technical Report CUED/F-
200021-111968/1 and 200020-107534/1. INFENG/TR82). University of Cambridge.
Robinson, A. J. (1994). An application of recurrent
References nets to phone probability estimation. IEEE Trans-
actions on Neural Networks, 5, 298–305.
Bengio., Y. (1999). Markovian models for sequential
Schraudolph, N. N. (2002). Fast Curvature Matrix-
data. Neural Computing Surveys, 2, 129–162.
Vector Products for Second-Order Gradient De-
Bishop,C.(1995). NeuralNetworksforPatternRecog- scent. Neural Comp., 14, 1723–1738.
nition, chapter 6. Oxford University Press, Inc.
Schuster, M., & Paliwal, K. K. (1997). Bidirectional
Bourlard, H., & Morgan, N. (1994). Connnectionist recurrent neural networks. IEEE Transactions on
speech recognition: A hybrid approach. Kluwer Aca- Signal Processing, 45, 2673–2681.
demic Publishers.
Werbos, P. (1990). Backpropagation through time:
Bridle, J. (1990). Probabilistic interpretation of feed- What it does and how to do it. Proceedings of the
forward classification network outputs, with re- IEEE, 78, 1550 – 1560.

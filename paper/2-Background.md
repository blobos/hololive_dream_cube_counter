# 2 Background

## 2.1 What OCR has to do

Each OCR input is a cropped slot strip: one cube icon above a quantity pill that prints how many
cubes the slot holds. The stage returns that text, `1`, `1000`, `1.1K` or `4.1K`, which a later step
converts into an integer.

OCR splits into *detection* (where the text is), *recognition* (which characters) and *decoding*
(how per-position scores become one string); Figure 3 adds parsing.

Two scores are reported. The *exact inventory score* is the whole-image inventory match, so it mixes
detection, color classification and reading; the *slot-text score* is the string read from one pill,
and so isolates the reader: reading `1000` where the pill says `1K` passes the second and fails the
first. Pill text admits only digits, a decimal point and `K`, so a whitelist is safe, and `I` or `l`
cannot be reported where only `1` is legal.

```mermaid
flowchart TB
    IN["slot strip<br/>cube icon + quantity pill"] --> D["detection<br/>where is the text?<br/>locate the pill or its text box"]
    D --> R["recognition<br/>what characters?<br/>one score per position"]
    R --> DEC["decoding<br/>how do the scores become one string?<br/>1.1K"]
    DEC --> P["parsing<br/>how does that string become a number?<br/>1.1K becomes 1100"]
    P --> OUT["inventory"]
```

*Figure 3. The OCR stage, separated into detection, recognition, decoding and parsing.*

## 2.2 How OCR developed

Tesseract, the pre-deep-learning approach, cuts before it classifies: it groups dark pixels into
blobs and lines, chops fixed-pitch words at character cells, then classifies each piece (Smith,
2007). That assumes a boundary exists, and at this scale a thin digit can touch its neighbor or lose
its stem, so the cut fails before classification starts. The early pipeline recorded `3` for `35`
and `4K` for `1K`, and the second motivated the switch to EasyOCR.

Deep learning replaced the cut with learned sequence prediction: residual connections made deep
convolutional backbones trainable (He et al., 2016), and depthwise separable convolutions made them
cheap for a CPU (Howard et al., 2019).

## 2.3 Three families

All three reduce a crop to features to characters, differing only in how order is carried.

### 2.3.1 CNN + BiLSTM + CTC

CRNN removed the cut by training feature extraction, sequence modeling and transcription jointly on
lines (Shi et al., 2017); CTC mapped an unsegmented sequence to a string without per-step alignment
(Graves et al., 2006); CRAFT predicted character regions and affinity, as word boxes fit curved text
badly (Baek et al., 2019).

CRAFT emits, from a VGG16-BN backbone, a region score peaked at character centers and an affinity
score high between adjacent characters, and connecting the thresholded pair yields boxes. The
recognizer reads a crop as vertical slices: a CNN gives one vector per slice, a bidirectional LSTM
reads both directions for context (Hochreiter & Schmidhuber, 1997), and CTC collapses the predictions.

Failures follow from sequence: recurrence cannot parallelize, affinity assumes co-linear characters,
and per-position independence leaves no language model, which a short quantity string barely
triggers. EasyOCR is a toolkit, so its parts are cited individually; OnnxTR is its lighter instance, a
recognition-only CRNN on a MobileNetV3-Small extractor (Howard et al., 2019) whose depth is
undocumented [CITATION NEEDED].

### 2.3.2 Fully convolutional and attention CTC

Recurrence is the throughput bottleneck, so the PP-OCR line buys accuracy through efficient
convolution and attention at small parameter counts (Cui et al., 2025), and PP-OCRv6 argues that
mobile backbones had reached their structural capacity before rebuilding both stages around one
lightweight block (Zhang et al., 2026), while criticizing vision-language models for poor
localization, hallucination and cost (the authors' own framing).

RapidOCR serves PP-OCRv6 small here. Detection runs an LCNetV4 backbone, whose block separates spatial
from channel mixing for independent tuning and reparameterization, into a RepLKFPN neck that gains a
wide receptive field from few parameters by merging dilated depthwise branches into one 7×7 filter at
inference. Recognition reuses LCNetV4 at a stride preserving the line's width, then a LightSVTR neck
that scans locally before global attention, and a dual head: CTC at inference for parallel decoding,
with an attention-based NRTR branch used only in training as a regularizer.

Its advantage is parallelism, and its cost is dependence on a good crop, since CTC-only inference
has no language model to settle an ambiguous glyph such as one against eleven, while its precision
comes from curated rather than bulk training data (Cui et al., 2025).

### 2.3.3 Generative vision-language model

Tuned ensemble document pipelines are laborious and their errors compound, so one model converting a
whole page is attractive (Nassar et al., 2025); SmolVLM showed one fits in a few hundred million
parameters (Marafioti et al., 2025), and SmolDocling-256M trains that budget for documents.

Its stack is a SigLIP patch-16/512 visual encoder whose patch features are folded by pixel shuffle
into channels, an MLP projector into the language model's space, and a SmolLM2 decoder that emits the
answer one token at a time as DocTags, XML-like markup recording element type, content and location.

That buys flexibility: one prompt can request a number, a table, or a page. It also brings
weaknesses. Decoding is sequential and slow beside one forward pass, and pixel shuffle trades spatial
resolution for token count, which the SmolVLM authors note impairs the precise localization OCR
depends on. The SmolDocling authors also report missing tags, malformed structure and repetition
loops. Prompting it for one quantity is our adaptation.

## 2.4 Comparison and relevance

```mermaid
flowchart TB
    IN["quantity-pill crop<br/>(one short line of digits)"]
    subgraph F1["1 · CNN + BiLSTM + CTC"]
        direction LR
        A1["CRAFT heatmaps<br/>region + affinity"] --> A2["CNN column features"] --> A3["BiLSTM<br/>left and right context"] --> A4["CTC decode"]
    end
    subgraph F2["2 · fully convolutional / attention CTC"]
        direction LR
        B1["detector<br/>LCNetV4 + RepLKFPN"] --> B2["LCNetV4 + LightSVTR<br/>local scan, then global attention"] --> B3["CTC decode<br/>(parallel)"]
    end
    subgraph F3["3 · generative VLM"]
        direction LR
        C1["SigLIP encoder"] --> C2["pixel shuffle<br/>+ MLP projector"] --> C3["SmolLM2 decoder<br/>one token at a time"]
    end
    IN --> A1
    IN --> B1
    IN --> C1
    A4 --> OUT["text string"]
    B3 --> OUT
    C3 --> OUT
```

All three are bounded by crop quality, the tight-margin axis of Section 3.1, which is why
preprocessing was varied separately from engine choice. They divide on how character *order* is
represented, state through time, feature-map position, or emitted tokens, and that choice sets cost:
recurrence and autoregression are sequential, convolution and attention parallel. Tesseract is no
fourth family (Smith, 2007). Table 1 covers all four.

*Table 1. The three reader families, with the historical baseline for contrast.*

| Family | Example | How it reads | Main strength | Main limitation | Best fit |
|---|---|---|---|---|---|
| CNN + BiLSTM + CTC | EasyOCR (CRAFT + CRNN) | Detector heatmaps, then CNN column features read both ways by a recurrent layer, decoded by CTC | Small, CPU-friendly, no lexicon, variable-length output | Sequential; needs separable, roughly straight text; no internal language model | Short, clean horizontal strings on modest hardware |
| Fully convolutional / attention CTC | RapidOCR with PP-OCRv6 small | Lightweight convolutional backbone, local-then-global attention, parallel CTC decode | Parallel decoding, few parameters, predictable cost | Depends on crop; CTC-only inference leaves ambiguous glyphs unresolved | Single-line, small-vocabulary fields in a tight crop |
| Generative VLM | SmolDocling-256M on SmolVLM-256M | SigLIP encoder, pixel shuffle, projector, autoregressive decoder emitting DocTags | One-pass structured conversion, flexible prompting | Slow sequential decoding, coarse localization, hallucination and repetition | Whole-page structure, not isolated numbers |
| *Historical baseline (not a family)* | Tesseract | Connected components, line finding, a classifier over character shapes | Transparent staged pipeline, no sequence model | Needs binarized, cleanly segmented text; brittle on overlay text | Illustrating the pre-deep-learning starting point |

## 2.5 Beyond the three OCR reader families

Two further approaches answer the cube question rather than the quantity question, so neither is a
fourth reader family. A dual-encoder contrastive model (CLIP) embeds an image and a text prompt into
one space so matching pairs land close (Radford et al., 2021); because a label can be supplied at
inference, the eight cube labels could be described rather than learned, though it must rank the
candidates given and so cannot report that no cube is present. Semantic segmentation
(FCN, DeepLabV3) gives a mask rather than a string (Long et al., 2015; Chen et al., 2017) and could
replace the hand-written HSV masks, though its vocabulary is fixed and the COCO-pretrained models
here lack a cube class.

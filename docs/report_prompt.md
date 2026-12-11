# Prompt to send to a writing chat

A self-contained prompt for drafting the CIS606 course paper. Copy everything between the `---`
markers into a fresh chat and attach the five documents listed below; the attachments are the
project's complete experimental record, and the prompt tells the writer how to use them.

Companion documents worth reading first:

- [Framework families](./framework_families.md) — the measured five-family comparison.
- [Colour normalization experiments](./color_normalization_experiments.md) — the 0/55 → 55/55 ablation.
- [Cube counter experiments](./cube_counter_experiments.md) — the chronological log and HSV provenance.
- [OCR engine matrix](../experiments/experiment_files/experiments/ocr_engine_matrix.md) — engine ×
  preprocessing tables and per-failure detail.
- [README](../README.md) — the baseline pipeline and its configuration.

## Files to attach (in this order)

1. `docs/framework_families.md`
2. `docs/color_normalization_experiments.md`
3. `experiments/experiment_files/experiments/ocr_engine_matrix.md`
4. `docs/cube_counter_experiments.md`
5. `README.md`

---

You are helping me write a research-style course paper for **CIS606 Creative Technology**, worth 60% of the module grade. Write the paper from the five attached documents, which are the complete experimental record of my project. Do not invent evidence.

## My project in one paragraph

A screenshot-reading tool for the game *Hololive Dreams*. The game shows a dialog listing gem items, each with an icon (colour + size) and a quantity printed on a pale "pill" capsule underneath. Players trading gems need the total counts per gem type. I built an OpenCV + EasyOCR pipeline that crops the dialog, detects occupied slots by finding the quantity pills, classifies each gem by HSV colour masks plus contour solidity, reads each quantity with OCR, and sums per label. It reaches 54/54 exact inventories on my unfiltered 1080p evaluation set.

The problem worth reporting is that **colour-cast captures break it completely**: 0/55 images exact, 128 mismatched labels, 47,125 absolute quantity error. My contribution is a self-calibrating pipeline that fixes this.

## What the paper must contain

The brief specifies nine required components. Cover all of them in this order, using these as section headings:

1. **Title and abstract** — the application problem, the proposed idea, the approach, and the main observed contribution.
2. **Problem background and motivation** — context, significance, target users/stakeholders, potential applications, and the limitations of existing solutions.
3. **Problem formulation and baseline pipeline** — define input, output, assumptions, evaluation criteria, and the conventional/baseline framework. The baseline is the HSV + EasyOCR pipeline.
4. **Related work and framework comparison** — critically review **at least three distinct deep-learning model/framework families**. For **each** one explain: its core idea, its architecture or workflow, its strengths, its limitations, and its suitability for this project. This section is worth 30% of the mark, 10% per family.
5. **Proposed innovation** — identify a specific gap or limitation, then describe a self-designed framework change, module, pipeline extension, or application-specific adaptation. Include a diagram or pseudocode.
6. **Implementation and preliminary evaluation** — pretrained models, tools, datasets, implementation choices, evaluation metrics, and the experiments I actually ran.
7. **Discussion** — expected benefits, limitations, risks, responsible use, and future improvements.
8. **Conclusion and references** — summarise the contribution and cite all sources consistently.

## The five framework families — use exactly these, with these numbers

The 30% section must be built from these measured results. Do not add families I did not evaluate.

| Family | Instance | Result in my project |
|---|---|---|
| CNN + BiLSTM + CTC scene-text | EasyOCR (CRAFT detector + CRNN) | 136/136 slot quantities correct; 0.045 s/image |
| Fully convolutional / attention CTC | RapidOCR (PP-OCRv6) | 136/136 slot quantities correct; 0.038 s/image — fastest |
| Generative document VLM | SmolDocling-256M (Idefics3) | 136/136 correct but ~12 s/image — 268× slower than EasyOCR for zero accuracy gain |
| Dual-encoder contrastive VLM | CLIP ViT-B/32, zero-shot | 128/136 gem labels, 39/54 exact inventories (72.2%) |
| Pretrained semantic segmentation | FCN-ResNet50, DeepLabV3-MobileNetV3 | Usable mask on only 2/189 and 72/189 slots |

Important architectural point, verified from the downloaded weights rather than from model names: **EasyOCR and RapidOCR are different families**, not two packagings of one. EasyOCR's checkpoint contains bidirectional LSTM weights (`SequenceModeling.1.rnn.weight_ih_l0` and `_l0_reverse`). RapidOCR's PP-OCRv6 recogniser has 57 Conv and 13 MatMul ops and **zero** LSTM or GRU — it is fully convolutional. SmolDocling is a generative Idefics3 VLM. Make this distinction; a reviewer who knows the field will check it.

Families 4 and 5 are the most interesting because they compete with my **hand-written HSV detector**, not with the OCR engines. Frame them that way.

## The innovation — this is 40% of the mark, get it right

Do **not** present the innovation as "I used EasyOCR with some preprocessing." The brief explicitly says that "simply calling a pretrained model or assembling existing tools without clear rationale is not, by itself, a strong innovation."

The innovation is a **self-calibrating, layout-invariant inventory reader**. State it as one principle with three instantiations:

> All three components replace a hard-coded constant with a quantity measured from the input at inference time.

1. **Pill-referenced white balance.** The quantity pill is a near-white capsule present in *every* dialog. The system uses it as an in-scene grey-card reference and derives per-channel gains from its median bright colour, then applies those gains before colour thresholding. This takes the colour-cast set from **0/55 to 55/55 exact**, collapsing 128 mismatched labels and 47,125 absolute quantity error to zero. This is the headline result — it demonstrates the insight that *the scene contains its own calibration target*.
2. **Pill-row-derived geometry.** Rows are measured from detected pills instead of fixed vertical fractions, so dialogs that wrap onto a second row are counted correctly. 54/54 on the unfiltered set including one genuine wrapped dialog; works on 2048×921 phone captures that break the hard-coded crop.
3. **Panel-relative auto-crop.** Dialog panel detection removes the hard-coded 1920×1080 crop box.

Present the 0/55 → 55/55 comparison as a table. It is the strongest evidence in the paper.

## Honesty constraints — the brief penalises fabrication

These are non-negotiable:

- **Do not invent citations.** The repository currently contains no references at all. You may cite only work I can verify: CRAFT, CRNN, PP-OCR, SmolDocling, Idefics3, CLIP, EasyOCR, OpenCV, PyTorch. For anything else, insert a clearly marked `[CITATION NEEDED — verify before submission]` placeholder rather than inventing a plausible-looking reference. A fabricated reference is worse than a missing one.
- **Report support counts for per-class figures.** My 136 labelled slots are unevenly distributed: green small 54, yellow small 26, green big 13, yellow big 13, blue small 10, blue big 10, red big 5, red small 5. Aggregate figures (54/54, 136/136) are fine. But **never quote a per-class accuracy percentage** for the red classes — 5 samples cannot support a rate. Write "5/5" as a count, not "100%".
- **State the CPU-only constraint plainly.** All timings are CPU. The installed GPU was unusable because the driver reported CUDA 12.4 while torch is a CUDA 13 build. Present this as a portability property (the pipeline runs on any device), not as an excuse.
- **Separate my work from reused work.** Be explicit about which components are pretrained models I called versus modules I designed. The brief requires this.
- **The segmentation result is a null result.** Do not dress it up as a success. It shows a generic COCO segmenter is the *wrong tool* here because COCO assigns 99.8% background probability to a gem tile, not because of a tuning failure. A null result honestly reported is a strength.
- **The CLIP result is also a loss.** Worth about a page: CLIP classifies gems at 94% per slot with no training, but it cannot reject the orb that sits in every dialog. A softmax over eight gem labels must name something, so it invented 41 gems out of orbs (predicting 177 labels where the ground truth has 136). Adding negative "no gem" prompts fixed the invented gems but gave no usable threshold, because gem and orb confidence distributions overlap — gem 1st percentile 0.448 versus orb median 0.451. That is a textbook open-set recognition failure, and the hand-written pipeline already solves it implicitly through its colour-dominance test. This is a genuinely interesting finding; explain it properly.
- **Disclose generative-AI assistance** in a short academic-integrity section at the end, outside the page count.

## Additional finding worth including

The shipped HSV bounds are hand-tuned constants with no recorded rationale. I measured them against the 136 labelled slots. Two results:

- The saturation floor of 120 keeps only **51–88%** of each class's own gem pixels. It works only because two other thresholds are co-tuned to that reduced signal, so the three constants are coupled — changing the colour bounds without re-checking the other two breaks detection.
- **Red genuinely crosses the hue wrap** (centres 172.9 and 175.3, spanning 173–179 and 0–31), so it needs two hue bands. The code had a commented-out second band as a guess; the measurement proves it is required.

Use this in the Discussion as an example of replacing magic numbers with measurement.

## Formatting

- **18–20 pages total**, excluding the reference list and academic integrity declaration. Target 5,000–6,000 words excluding references and appendices. State your word count at the end.
- Academic tone, third person or first person consistently, no marketing language.
- Every table from the attached documents can be reproduced. Label tables and number them.
- Include one architecture or pipeline diagram (describe it in text if you cannot draw it) for the proposed innovation, and one pseudocode block for the calibration step.
- Do not exceed 20 pages. If content overflows, cut background, not evaluation.

## Deliverable

Write the paper as a single markdown document with the numbered sections above. After the conclusion, provide:

1. A reference list of everything you cited, with any unverifiable entries marked.
2. The academic integrity / generative-AI declaration.
3. The word count.
4. A short list of anything you were unsure about or could not verify from the attachments, so I can check it.

Ask me nothing before starting; produce the full draft from the attachments.
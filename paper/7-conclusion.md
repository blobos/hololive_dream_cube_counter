# 7 Conclusion

Recording invested gems by hand across 54 characters is slow and error-prone, so this paper frames
the task as an inventory problem: each screenshot is cropped, occupancy comes from the pale quantity
pill, gem color and size from HSV masks, and optical character recognition (OCR) reads the printed
quantity, aggregated per gem type. Three reader families are compared: EasyOCR's CNN, bidirectional
LSTM and CTC recognizer; RapidOCR's fully convolutional, attention-based CTC recognizer (PP-OCRv6);
and the generative vision-language model SmolDocling.

The pipeline produced exact inventories on all 54 unfiltered 1080p screenshots. A yellow cast defeated
the uncorrected run, and pill-neutral calibration, using the pale pill as an in-scene reference,
recovered exact results on every filtered image with the control unchanged; row-derived geometry and
panel-relative cropping then extended it to wrapped dialogs and phone captures. The contribution is a
self-calibrating, layout-invariant design that measures color reference and grid geometry from each
image rather than assuming them.

Limitations, set out in Section 6.2, are small phone and dual-row cohorts, color correction tested on
only two 1080p sets, and slot-level labels only for the unfiltered set. Generic pretrained segmentation
gave a null result, and zero-shot CLIP could not reject the non-gem orb, an open-set failure. Future
work should widen the tested casts and layouts and pursue task-specific segmentation and calibration.

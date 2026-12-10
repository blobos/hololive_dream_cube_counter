"""Zero-shot gem classification with CLIP.

This is the fourth framework family in the comparison. The other three live in
``ocr_engines`` and all read the *quantity text*; CLIP instead classifies the
*gem tile*, which makes it the only learned competitor to the hand-written HSV
colour masks.

Why it is a genuinely different family rather than another scene-text variant:
EasyOCR, RapidOCR and OnnxTR are all "CNN detector, then CNN+CTC recogniser"
pipeline variants. SmolDocling is a generative Idefics3 document VLM that emits
an autoregressive token sequence. CLIP is a **dual-encoder contrastive** model:
a ViT image encoder and a text transformer are trained to place matching
image/text pairs in one embedding space, and classification is a nearest-prompt
lookup. Nothing is generated and no text is localised.

The classes and prompts are the eight gem labels from ``cube_counter``. Prompts
are template-ensembled the way the CLIP paper recommends, because a single
prompt is brittle on a domain as narrow as a stylised game icon.
"""

import numpy as np

import cube_counter as cc


CLIP_MODEL_ID = "openai/clip-vit-base-patch32"

# Template ensemble: one prompt per gem label, per template. Averaging the text
# embeddings over templates is what the CLIP paper calls prompt ensembling.
PROMPT_TEMPLATES = (
    "a screenshot icon of a {} gem",
    "a game inventory icon of a {} jewel",
    "a glossy {} crystal on a pale tile",
)

# Colours are named for the prompt, not for the internal label key.
COLOR_PROMPTS = {
    "red": "red",
    "blue": "blue",
    "yellow": "yellow",
    "green": "green",
}
SIZE_PROMPTS = {"small": "small diamond shaped", "big": "large four pointed star"}

# An open-set rejection class. Softmax over eight gem labels has no way to say
# "none of these", so the orb tile that sits in every dialog is forced into a
# gem class. Adding explicit negative prompts gives it somewhere to go.
NEGATIVE_PROMPTS = (
    "a screenshot of a colourful orb with no gem",
    "an empty inventory tile",
    "a game UI button",
)
NEGATIVE_LABEL = "no gem"

DEFAULT_MIN_SCORE = 0.0


def gem_labels():
    """Returns the eight inventory labels, in the production output order."""
    return list(cc.LABEL_ORDER)


def build_prompts(labels=None):
    """Returns (labels, prompt_texts, prompt_to_label_index) for CLIP.

    The negative prompts occupy one extra slot at the end of ``labels``, so a
    prediction index equal to that slot means "reject this tile".
    """
    labels = labels or gem_labels()
    texts = []
    mapping = []
    for index, label in enumerate(labels):
        colour, size = label.split(" ", 1)
        phrase = f"{COLOR_PROMPTS.get(colour, colour)} {SIZE_PROMPTS.get(size, size)}"
        for template in PROMPT_TEMPLATES:
            texts.append(template.format(phrase))
            mapping.append(index)

    negative_index = len(labels)
    for text in NEGATIVE_PROMPTS:
        texts.append(text)
        mapping.append(negative_index)

    return labels, texts, np.array(mapping, dtype=np.int64)


def slot_tile(img_bgr, slot_index, num_slots=cc.NUM_SLOTS,
              bottom_frac=cc.GEM_ZONE_BOTTOM_FRAC):
    """Cuts the gem tile of one slot, excluding the quantity pill below it."""
    width = img_bgr.shape[1] // num_slots
    height = int(img_bgr.shape[0] * bottom_frac)
    return img_bgr[:height, slot_index * width:(slot_index + 1) * width]


class ClipGemClassifier:
    """Wraps CLIP as ``classify(img_bgr, slot_indices) -> {slot: info}``."""

    def __init__(self, model_id=CLIP_MODEL_ID, device=None, labels=None):
        import torch
        from transformers import CLIPModel, CLIPProcessor

        self._torch = torch
        self._model = CLIPModel.from_pretrained(model_id)
        self._processor = CLIPProcessor.from_pretrained(model_id)
        self._device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self._model.to(self._device).eval()

        self.labels, texts, self._prompt_index = build_prompts(labels)
        self._text_embeddings = self._embed_texts(texts)

    def _embed_texts(self, texts):
        torch = self._torch
        with torch.no_grad():
            inputs = self._processor(
                text=texts, return_tensors="pt", padding=True
            ).to(self._device)
            features = self._model.get_text_features(**inputs)
        features = features / features.norm(dim=-1, keepdim=True)
        return features

    def _embed_images(self, images_rgb):
        torch = self._torch
        with torch.no_grad():
            inputs = self._processor(
                images=images_rgb, return_tensors="pt"
            ).to(self._device)
            features = self._model.get_image_features(**inputs)
        features = features / features.norm(dim=-1, keepdim=True)
        return features

    def _label_scores(self, image_features):
        """Averages prompt similarities per label, returning a label x image array."""
        import torch

        similarity = image_features @ self._text_embeddings.T
        # Average the templates belonging to each label, then softmax over labels
        # so the score reads as a probability rather than a raw cosine. The last
        # label is the negative/rejection class.
        label_index = torch.as_tensor(self._prompt_index, device=similarity.device)
        num_labels = int(self._prompt_index.max()) + 1
        stacked = torch.zeros(
            (num_labels, similarity.shape[0]), device=similarity.device
        )
        for index in range(num_labels):
            stacked[index] = similarity[:, label_index == index].mean(dim=1)
        return torch.softmax(stacked * 100.0, dim=0)

    def classify(self, img_bgr, slot_indices, min_score=DEFAULT_MIN_SCORE):
        """Returns {slot_index: {"color", "size", "label", "slot_index", "score"}}."""
        import cv2

        if not slot_indices:
            return {}

        tiles = [slot_tile(img_bgr, i) for i in slot_indices]
        images_rgb = [cv2.cvtColor(tile, cv2.COLOR_BGR2RGB) for tile in tiles]

        features = self._embed_images(images_rgb)
        scores = self._label_scores(features).cpu().numpy()

        slots = {}
        negative_index = len(self.labels)
        for column, slot_index in enumerate(slot_indices):
            best = int(np.argmax(scores[:, column]))
            confidence = float(scores[best, column])
            if best == negative_index or confidence < min_score:
                continue
            label = self.labels[best]
            colour, size = label.split(" ", 1)
            slots[slot_index] = {
                "color": colour,
                "size": size,
                "label": label,
                "slot_index": slot_index,
                "score": round(confidence, 4),
                "signal_pct": round(confidence * 100, 1),
            }
        return slots


_classifier = None


def get_classifier(model_id=CLIP_MODEL_ID):
    """Creates the CLIP classifier once, on first use."""
    global _classifier
    if _classifier is None:
        _classifier = ClipGemClassifier(model_id=model_id)
    return _classifier


def reset_classifier_cache():
    """Forces the next call to reload the model."""
    global _classifier
    _classifier = None


def detect_gems_by_clip(img_bgr, slot_indices=None, min_score=DEFAULT_MIN_SCORE,
                        num_slots=cc.NUM_SLOTS, verbose=False):
    """Drop-in replacement for ``detect_gems_by_grid`` using CLIP instead of HSV."""
    if slot_indices is None:
        slot_indices = cc.find_occupied_slots(img_bgr, num_slots=num_slots)

    slots = get_classifier().classify(img_bgr, slot_indices, min_score=min_score)
    if verbose:
        for i in sorted(slot_indices):
            if i in slots:
                print(f"  [debug] slot {i}: {slots[i]['label']} "
                      f"(clip {slots[i]['score']:.3f})")
            else:
                print(f"  [debug] slot {i}: no confident CLIP label; ignoring it")
    return slots
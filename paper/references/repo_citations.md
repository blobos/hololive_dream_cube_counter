# Model papers and repository citations

Links for the models and implementations evaluated in this project. Paper links
identify the method or architecture; repository and model-card links identify
the code or pretrained weights used. For implementations without a dedicated
research paper, cite the upstream project.

| Experiment/model | Paper or method | Code, model, or weights |
|---|---|---|
| HSV color masks (OpenCV) | No learned-model paper; this is the project's hand-tuned HSV baseline. | [OpenCV](https://github.com/opencv/opencv) |
| EasyOCR | [CRAFT](https://arxiv.org/abs/1904.01941); [CRNN](https://arxiv.org/abs/1507.05717); [CTC reference in this folder](OCR/easyOCR-CTC_icml_2006.md) | [EasyOCR](https://github.com/JaidedAI/EasyOCR) |
| RapidOCR / PP-OCRv6 | [PP-OCRv6](https://arxiv.org/abs/2606.13108) | [RapidOCR](https://github.com/RapidAI/RapidOCR) (inference toolkit); [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR) (upstream OCR project and model source) |
| OnnxTR (`crnn_mobilenet_v3_small`) | [CRNN](https://arxiv.org/abs/1507.05717); [MobileNetV3](https://arxiv.org/abs/1905.02244) | [OnnxTR](https://github.com/felixdittrich92/OnnxTR); [docTR](https://github.com/mindee/doctr) (upstream project) |
| SmolDocling-256M | [SmolDocling](https://arxiv.org/abs/2503.11576); [SmolVLM](https://arxiv.org/abs/2504.05299) | [SmolDocling model card](https://huggingface.co/docling-project/SmolDocling-256M-preview); [Docling](https://github.com/docling-project/docling); [Transformers](https://github.com/huggingface/transformers) |
| CLIP ViT-B/32 | [CLIP](https://arxiv.org/abs/2103.00020) | [OpenAI CLIP](https://github.com/openai/CLIP); [ViT-B/32 checkpoint](https://huggingface.co/openai/clip-vit-base-patch32) |
| FCN-ResNet50 | [Fully Convolutional Networks for Semantic Segmentation](https://arxiv.org/abs/1411.4038); [ResNet](https://arxiv.org/abs/1512.03385) | [FCN project](https://github.com/shelhamer/fcn.berkeleyvision.org); [torchvision](https://github.com/pytorch/vision) implementation and pretrained weights |
| DeepLabV3-MobileNetV3-Large | [DeepLabV3](https://arxiv.org/abs/1706.05587); [MobileNetV3](https://arxiv.org/abs/1905.02244) | [torchvision](https://github.com/pytorch/vision) implementation and pretrained weights |
| Tesseract (historical comparison) | [An Overview of the Tesseract OCR Engine](https://research.google/pubs/an-overview-of-the-tesseract-ocr-engine/) | [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) |

**Notes**

- The project uses torchvision's pretrained `fcn_resnet50` and
  `deeplabv3_mobilenet_v3_large` models; the FCN and DeepLab papers describe
  the model families, while torchvision is the implementation/weight source.
- The PP-OCRv6 paper describes PP-OCRv6, while RapidOCR is the runtime used by
  this project. Cite both for the tested RapidOCR/PP-OCRv6 setup.
- OnnxTR is an ONNX-based docTR implementation and does not have a separate
  architecture paper identified here. Cite its repository plus the CRNN and
  MobileNetV3 papers for the configured recognizer.

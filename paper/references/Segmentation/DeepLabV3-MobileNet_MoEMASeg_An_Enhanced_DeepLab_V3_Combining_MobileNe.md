MoEMASeg: An Enhanced DeepLab V3 Combining
MobileNet V2 and EMA
Weili Chen
Guangdong Communication Polytechnic
Xin Guo
Guangdong Communication Polytechnic
Lingui Li
Guangzhou College of Commerce
Article
Keywords:
Posted Date: April 23rd, 2025
DOI: https://doi.org/10.21203/rs.3.rs-6237306/v1
License:   This work is licensed under a Creative Commons Attribution 4.0 International License.
Read Full License
Additional Declarations: No competing interests reported.

MoEMASeg: An Enhanced DeepLabV3 Combining
MobileNetV2 and EMA
Weili Chen ¶1, Xin Guo ¶1, Lingui Li ¶2*,
1 School of Mechanical and Electrical Engineering, Guangdong Communication
Polytechnic, Guangzhou, Asia, China
2 School of Modern Information Industry, Guangzhou College of Commerce,
Guangzhou, Asia, China
¶Membership list can be found in the Acknowledgments section.
* Corresponding Author: mddll8945@gmail.com
1 Abstract
Computer vision has become ubiquitous, with artificial intelligence continuously
evolving, and deep learning emerging as one of the primary approaches in image
processing. While the current DeepLabV3+ based image segmentation algorithm
achieves high accuracy, its computational complexity, resource consumption, and
intricate feature maps result in substantial processing time, making it unsuitable for
real-time applications. In this paper, we propose an improved DeepLabV3 image
segmentation algorithm (MoEMASeg). The proposed method employs the lightweight
MobileNetV2 as the backbone feature extraction network and incorporates an EMA
(Efficient Multi-Scale Attention), which effectively reduces the model’s parameters and
computational overhead. Additionally, the EMA module enhances image semantic
segmentation performance by facilitating better integration of multi-scale features. We
adopt a combined loss function incorporating cross-entropy and Dice coefficient to
further improve segmentation accuracy. Experimental validation is conducted on the
PASCAL-VOC dataset, evaluating the model across multiple dimensions including
accuracy, parameter count, and inference time. The experimental results demonstrate
that our improved method significantly reduces the parameter count compared to the
original DeepLabV3, while achieving an MIoU of 87.15%. This represents a substantial
reduction in algorithmic complexity and execution time while maintaining segmentation
quality. The proposed model exhibits robust performance in object contour detection
and provides a novel technical solution for real-time lightweight image segmentation
applications.
2 Author summary
Chen Weili, Female, graduated from South China University of Technology, previously
worked at the School of Information Technology Engineering of Guangzhou Business
School and obtained the title of Associate Professor. Currently employed at Guangdong
Communication Polytechnic, main research direction is embedded technology, artificial
intelligence, and image processing applications in robots.
Guo Xin,Female,employed at Guangdong Communication Polytechnic, main research
direction is artificial intelligence and image processing.
LinGui li, Male, Undergraduate student at Guangzhou College of Commerce, he is 1
committed to the field of computer vision algorithm research, participated in a number 2
of scientific research projects, and published many articles in academic journals. 3
March 25, 2025 1/21

3 Introduction
4
With the rapid development of artificial intelligence technology, computer vision, as one 5
of the core fields of modern information processing, plays a pivotal role in various 6
domains including industry, healthcare, and transportation. Image segmentation, as a 7
fundamental task in computer vision, aims to partition image regions with similar 8
features at the pixel level, providing essential support for higher-level tasks such as 9
object detection and scene understanding [1]. In practical applications, image 10
segmentation technology has penetrated into various scenarios including smart homes, 11
autonomous driving, and medical diagnosis. For instance, smart home systems collect 12
environmental information through camera equipment and utilize image segmentation 13
technology to achieve scene understanding and intelligent interaction. The advent of 14
deep learning has brought revolutionary breakthroughs in image segmentation, with 15
DeepLabV3+ emerging as one of the most representative segmentation networks due to 16
its excellent performance [2]. However, this network still faces challenges such as high 17
computational complexity, large parameter counts, and insufficient edge segmentation 18
accuracy in practical applications, with these limitations significantly impacting its 19
deployment on resource-constrained devices. Particularly in scenarios with stringent 20
real-time requirements, such as mobile terminals, balancing reduced model complexity 21
while maintaining segmentation accuracy has become a critical challenge in current 22
research [3]. 23
Image segmentation involves pixel-level classification, where each pixel in an image is 24
assigned to a specific category, enabling the extraction of key information from images. 25
For years, image segmentation has attracted significant attention from researchers in 26
image processing. The field of image segmentation has evolved significantly over the 27
decades, and with the advent of deep learning, traditional image segmentation methods 28
have been largely transformed or superseded by deep learning-based algorithms. 29
Traditional image segmentation algorithms, rooted in digital image processing and 30
mathematical principles, have provided fundamental methodologies and insights for 31
current technologies. Leading research teams from organizations like Google continue to 32
actively develop more efficient and accurate image segmentation models. To facilitate 33
this research, deep learning frameworks such as TensorFlow, PyTorch, and Keras have 34
been developed and made available to the research community. 35
In image segmentation, the DeepLab [4] family has emerged as the current 36
mainstream model architecture. From 2015 to 2018, DeepLab underwent four major 37
iterations of development. The first generation employed VGG-16 as the backbone 38
feature extraction network for pixel-level classification. However, image segmentation 39
requires fine-grained details, and deep convolutional networks face challenges with 40
decreasing feature resolution and spatial invariance, which leads to reduced spatial 41
accuracy. To address these limitations, the second version incorporated conditional 42
random fields to enhance detail capture capability and introduced the Atrous Spatial 43
Pyramid Pooling (ASPP) module, enabling the neural network to encode multi-scale 44
features into fixed-size feature maps. In the third version, the authors redesigned the 45
ASPP module and introduced the Encoder-Decoder architecture, facilitating multi-scale 46
information fusion from images and improving the network’s segmentation capabilities. 47
The final version, DeepLabV3+ [5], released in 2018, achieved significant improvements 48
by adopting the Xception [6] backbone network, which demonstrated substantially 49
higher performance compared to the previously used ResNet [7] architecture. 50
The Xception network, developed by Google, represents a significant improvement 51
over the InceptionV3 architecture [8]. The key architectural differences lie in two 52
innovative features: the depthwise separable convolution module and the residual 53
module, which replace the multi-dimensional convolutions found in the original 54
Inception network. The depthwise separable convolution implemented in Xception 55
March 25, 2025 2/21

differs from conventional implementations in its operation sequence: it first performs a 56
1×1 (pointwise) convolution followed by a 3×3 depthwise convolution. This specific 57
ordering, combined with the omission of the ReLU activation layer between 58
convolutions, helps preserve image information integrity more effectively. 59
This paper proposes an improved DeepLabV3+ algorithm (MoEMA-DeepLabV3+) 60
to address the aforementioned challenges. The proposed method significantly reduces 61
model parameters by adopting the lightweight MobileNetV2 [9] as the backbone 62
network and incorporates the EMA [10] module to enhance edge feature extraction 63
capabilities. Additionally, we optimize the ASPP module to improve multi-scale feature 64
fusion performance. These improvements collectively address the limitations of the 65
original DeepLabV3+ network in practical applications, offering a novel technical 66
solution for lightweight image segmentation. Image segmentation techniques have 67
evolved from traditional approaches to deep learning methods. Early image 68
segmentation relied primarily on classical digital image processing algorithms, including 69
threshold segmentation, region growing, and edge detection. While these methods are 70
computationally efficient, they often demonstrate limited performance in complex 71
scenes. The advancement of deep learning technology, particularly the enhancement of 72
frameworks like TensorFlow and PyTorch, has led to breakthrough developments in 73
image segmentation. Notably, the introduction of Fully Convolutional Networks (FCN) 74
established a new paradigm for end-to-end semantic segmentation. 75
The development of image segmentation techniques has undergone an evolutionary 76
process from traditional methods to deep learning methods.Early image segmentation 77
mainly relied on classical algorithms of digital image processing, such as threshold 78
segmentation, region growing and edge detection [11]. Although these methods are 79
computationally simple, they often perform poorly when dealing with complex 80
scenes.With the development of deep learning technology, especially the improvement of 81
frameworks such as TensorFlow and PyTorch, image segmentation methods based on 82
deep learning have made breakthroughs, and the proposal of Fully Convolutional 83
Networks (FCN) has created a new paradigm of end-to-end semantic segmentation [12]. 84
In recent years, lightweight network design has become a research hotspot. The 85
lightweight networks represented by the MobileNet series [13] have significantly reduced 86
computational complexity while maintaining high performance through innovative 87
designs such as depthwise separable convolutions. However, preserving the detailed 88
information and edge features required for image segmentation during the lightweight 89
process remains a challenging issue. Particularly when dealing with multi-scale targets, 90
it is crucial to strike a good balance between feature extraction capability and 91
computational efficiency. Existing studies indicate that there are still contradictions 92
between model parameters and real-time requirements, trade-offs between multi-scale 93
feature extraction and computational efficiency, and balancing acts between edge detail 94
preservation and network lightweight design in the field of image segmentation. For 95
instance, PSPNet [14] effectively enhances multi-scale feature aggregation capabilities 96
through pyramid pooling strategies, but its computational complexity is relatively high. 97
In comparison, ESPNet [15] adopts a lightweight design that enables real-time 98
processing on resource-constrained devices, but compromises on detail processing. 99
These challenges have motivated us to propose improvements in this paper, aiming to 100
achieve efficient and accurate lightweight image segmentation algorithms through 101
innovative network structure design and optimization strategies. 102
Analysis of the Xception network, which serves as the backbone feature extraction 103
network in the current DeepLabV3+ model, reveals its strong image segmentation 104
capabilities. However, detailed study shows that despite the effectiveness of depthwise 105
separable convolution and spatial pyramid pooling in capturing rich feature information, 106
the grid effects from dilated convolutions lead to information discontinuity. This results 107
March 25, 2025 3/21

in several limitations in the DeepLabV3+ network structure: loss of target feature 108
details, insufficient edge processing capabilities, and suboptimal pixel information 109
extraction. Furthermore, the Xception backbone network makes the entire model 110
computationally intensive throughout its lifecycle - from construction to training and 111
deployment. Therefore, this paper proposes optimizations to DeepLabV3+ from 112
multiple perspectives, which can be summarized as follows: 113
• MobileNetV2 replaces the original Xception backbone network, serving as the 114
primary feature extraction network in DeepLabV3+. In convolutional neural 115
networks, the backbone network plays a crucial role in feature extraction. In this 116
architecture, the backbone network functions as part of the encoder, with its 117
primary responsibility being input image feature extraction. 118
• Null space pyramid pooling can accept input images of various sizes, which 119
effectively avoids the problem of modifying the image size leading to a decrease in 120
the accuracy of segmentation.Since the dataset has more life-like scenes, it is more 121
testing for the edge details, and the ASPP module in the algorithm is 122
improved.The problem of decreasing the accuracy of segmentation due to 123
modification of image size is effectively avoided. 124
• Up-sampling is performed with a bilinear interpolation method.This method 125
allows the model to scale the numerical variables in an interpolation function in 126
both directions during the upsampling process.This maintains the smoothness and 127
continuity of the image to some extent and avoids the jagged effects or distortions 128
that may be associated with simple interpolation methods. 129
• The Efficient Multi-Scale Attention (EMA) is introduced as a feature 130
enhancement unit. By combining horizontal and vertical axial pooling for global 131
context extraction with large kernel bar convolutions for adaptive calibration, this 132
module significantly improves boundary perception. In complex scene 133
segmentation tasks, the EMA module enhances both boundary localization 134
accuracy and category discrimination. 135
4 Materials and methods
136
4.1 Depthwise Separable Convolution
137
Depthwise separable convolution differs from standard convolution by decomposing the 138
operation into two components: depthwise convolution (DW) and pointwise convolution 139
(PW). In standard convolution, each kernel performs computational superposition 140
across all input channels simultaneously. In contrast, depthwise separable convolution 141
first applies independent kernel operations to each channel in the 2D plane (DW), 142
followed by a pointwise convolution (1×1 convolution) that captures cross-channel 143
interactions to generate the new feature map (PW). The computational complexity for 144
these operations is expressed in Eq (1.1) through Eq (1.3). 145
Y
1
= Ak·Ak·M ·PH ·PH (1.1)
Y
2
= M ·N ·PH ·PH (1.2)
Y = Y +Y (1.3)
1 2
The variables are defined as follows: AK ·AK represents the convolution kernel size, 146
M denotes the number of input channels, N represents the number of output channels, 147
and PH ·PH denotes the feature map dimensions (height and width). Let Y 1 represent 148
March 25, 2025 4/21

the computational operations required for DW convolution, Y 2 represent the operations 149
for PW convolution, and Y denote the total computational cost of each depthwise
150
separable convolution. The number of parameters for a standard convolution is 151
| expressed | in Eq | (2). |     |      |        |            |     | 152 |
| --------- | ----- | ---- | --- | ---- | ------ | ---------- | --- | --- |
|           |       |      | X   | = AK | ·AK ·N | ·M ·PH ·PH |     | (2) |
Thus, the Eq (3) yields the ratio of the number of parameters required for a 153
| depth-separable |     | convolution | to  | a conventional |     | convolution. |     |     |
| --------------- | --- | ----------- | --- | -------------- | --- | ------------ | --- | --- |
154
|     | Y   |     | Ak·Ak·M | ·PH | ·PH +M | ·N ·PH ·PH | 1 1  |     |
| --- | --- | --- | ------- | --- | ------ | ---------- | ---- | --- |
|     |     | =   |         |     |        |            | = +  | (3) |
|     | X   |     | AK      | ·AK | ·N ·M  | ·PH ·PH    | N A2 |     |
K
Assuming that the given number of convolution kernels is 128 and the convolution
155
kernel is of 3×3 size, two convolution operations are performed under the same 156
premise, and the ratio of the computational effort of the two is 1 + 1 ≈0.1189,
|     |     |     |     |     |     |     | 1 28 3× 3 | 157 |
| --- | --- | --- | --- | --- | --- | --- | --------- | --- |
while in a convolutional neural network, since A2 tends to take values greater than N. 158
K
Thus, by calculation and inference, a deeply separable convolution is roughly one-ninth
159
| the computational |     | effort | of a | normal | convolution. |     |     | 160 |
| ----------------- | --- | ------ | ---- | ------ | ------------ | --- | --- | --- |
Fig (1) and Fig (2) below show the specific operations of one ordinary convolution
161
and one depth-separable convolution, respectively. Although the operation of depth
162
separable convolution divides the steps of the traditional one operation into two 163
operations, the number of parameters of the model is greatly reduced, channel
164
separation is achieved, and more modules are stacked in this way, which can optimize 165
the model capability and be able to extract the feature information of the image more
166
quickly than direct convolution while the accuracy is maintained at a certain level. A
167
variety of feature extraction networks are used on this kind of convolutional approach 168
that is superior in terms of the number of parameters and training time, and the
169
| MobileNet        | series | of neural    | networks | is     | not an   | exception.  |          | 170 |
| ---------------- | ------ | ------------ | -------- | ------ | -------- | ----------- | -------- | --- |
| Fig 1. Schematic |        | diagram      |          | of the | ordinary | convolution | process. |     |
| 1.2 Dilated      |        | Convolutions |          |        |          |             |          | 171 |
In the image segmentation based on deep learning, the classification network is usually 172
used as the feature extraction network, through the Backbone after the feature samples
173
will be a series of down-sampling operations, and then through a series of up-sampling
174
operations, so as to restore the size of the original feature map.However, such operations 175
will first be the height and width of the image downsampling a certain number of times,
176
due to the subsequent need to restore the size of the original image through the use of 177
the upper, so the feature map height and width of the downsampling multiplier is too 178
large, there is a certain impact on the restoration of the original image, but also will
179
lose some of the details of the information as well as the smaller target, the loss of this 180
March 25, 2025 5/21

| Fig 2. Schematic | of  | the depth-separable | convolution | process. |     |
| ---------------- | --- | ------------------- | ----------- | -------- | --- |
information can not be restored through the up-sampling, which will lead to the effect
181
of the task of image segmentation is notIt is very obvious, at this time the null 182
| convolution | came into | being. |     |     |     |
| ----------- | --------- | ------ | --- | --- | --- |
183
Cavity convolution, also known as expansion convolution, this type of convolution is 184
able to increase the feature extraction sense field of view without changing the input
185
image width and height as well as at the same computational cost, so that feature
186
information can be extracted from multiple scales.A size of 3×3 standard convolution, 187
the convolution kernel size of 3×3, hollow convolution is different, the convolution
188
kernel elements in a certain gap, in the hollow convolution called this gap for the 189
expansion rate (also known as the hollow rate), the Fig (3) were 1, 2, 3 Dilation Rate of
190
the convolution schematic, from the figure can be adjusted to the hollow rate can better
191
grasp the distance between the convolution kernel elementsand thus control the size of 192
the feature extraction receptive field.Thus more scale information can be obtained by
193
| adjusting   | the null rate | of the convolution | kernel.  |     | 194 |
| ----------- | ------------- | ------------------ | -------- | --- | --- |
| Fig 3. Null | convolutional | comprehension      | diagram. |     |     |
Ordinary 3×3 convolution experience feeling field is 3×3=9, and when the void 195
convolution void rate of 2 feeling field is 5×5 equivalent exchange for the convolution
196
kernel volume size of 5×5 fully connected layer.The nassuming that the convolution 197
kernel size is designed as C and the void rate is r, the equivalent ordinary convolution 198
| and size F | are measured | as shown in | Eq (4): |     |     |
| ---------- | ------------ | ----------- | ------- | --- | --- |
199
|     |     | F = | C+(C−1)(r−1) | (4) |     |
| --- | --- | --- | ------------ | --- | --- |
The default initialization image (receptive field) is 1, followed by the receptive field 200
| for each layer | as shown | in Eq (5): |     |     | 201 |
| -------------- | -------- | ---------- | --- | --- | --- |
March 25, 2025 6/21

|     |     |     |     |     |     | Wi+1 | = Wi+(F | −1)·Si | (5) |
| --- | --- | --- | --- | --- | --- | ---- | ------- | ------ | --- |
W i+1) layer.Widenotes
( denotes the sensory field of the current convolutional the 202
sensory field of the upper convolutional layer, F denotes the size of the null 203
convolutional equivalent convolutional kernel, and Si denotes the product of the step
204
lengths of all the layers prior to the current layer, computed as shown in Equation (2.8): 205
i
|     |     |     |     |     |     | Si  | =   | Stridei | (6) |
| --- | --- | --- | --- | --- | --- | --- | --- | ------- | --- |
i+1
Y
Assuming that Fig (4) below are successive convolutions in sequence from left to
206
right, respectively, the feel-good field calculations are shown in Table (1) below. 207
Fig 4. Convolution of three different dilated convolutions with convolution
|                  |              | kernel      | 3, stride   | =   | 1, and         | dilation | rates | of 1, 2, and 4, respectively. |     |
| ---------------- | ------------ | ----------- | ----------- | --- | -------------- | -------- | ----- | ----------------------------- | --- |
| Table 1. Dilated | Convolution  | Calculation | Table       |     |                |          |       |                               |     |
|                  | Dilated Conv | Layer       | Si Dilation |     | F              |          |       | Wi+1                          |     |
|                  | 1            |             | 1 1         |     | 3              |          |       | 3                             |     |
|                  | 2            |             | 1 2         |     | 3+(3−1)(2−1)=5 |          |       | 3+(5−1)·1=7                   |     |
|                  | 3            |             | 1 4         |     | 3+(3−1)(4−1)=9 |          |       | 7+(9−1)·1=15                  |     |
In summary, the table shows that with a convolution kernel of 3, stride = 1, and null
208
rates of 1, 2, and 4, respectively, the convolution is able to obtain up to a 15×15 209
receptive field when the convolution reaches the third layer. 210
|     |     | 1.3 | ASPP |     |     |     |     |     |     |
| --- | --- | --- | ---- | --- | --- | --- | --- | --- | --- |
211
In DeepLab segmentation series of models, the original paper proposes a new module
212
i.e.ASPP, whose original structure is shown below in Fig (5).ASPP is Spatial Pyramid 213
Pooling with Null Convolution, which is able to realize the bridge connection of feature
214
pyramids of multiple dimensions in parallel, and it is able to strengthen the features
215
acquired before this step offeature extraction, and at the same time, regardless of the 216
size of the input image, ASPP is able to ultimately stabilize the output at a fixed size to
217
|     |     | obtain | the same | length | of      | the pooled | features. |     | 218 |
| --- | --- | ------ | -------- | ------ | ------- | ---------- | --------- | --- | --- |
|     |     | 1.4    | Xception |        | Network |            |           |     |     |
219
The Xception feature extraction network is a model that Google has improved on the 220
InceptionV3 network, but the structure of the two possesses a large difference, with the
221
difference being the introduction of two feature points, a depth-separable convolution 222
| March 25, 2025 |     |     |     |     |     |     |     |     | 7/21 |
| -------------- | --- | --- | --- | --- | --- | --- | --- | --- | ---- |

Fig 5. The structure of ASPP.
module, and a residual module, which replaces the multi-dimensional convolution of the 223
operation in the original Inception network.However, the depth-separable convolution in 224
the improved Xception has some differences from the normal depth-separable 225
convolution, which is reflected in the fact that the improved convolution first performs a 226
1×1 convolution operation, and then performs a 3×3 convolution operation, which is 227
to better protect the image information from being corrupted, and also does not add 228
aRelulayer. 229
The Xception model consists of three modules namely EntryFlow, MiddleFlow, and 230
ExitFlow, which have 4, 8, and 2 blocks respectively.In the middle of the Entry Block 231
and Exit Block, a special module is used, which can be divided into two sides, one side 232
of the depth-separable convolution for feature extraction, the other side is the use of 233
convolution to adjust the length and width of the residual block, due to the Xception 234
Entry Block to the input image needs to be adjusted to the length and width of the 235
Xception block, so in the depth of the two separable convolution needs to be Max after 236
the convolution.-pooling, and one side of the size is not adjusted will lead to the two 237
sides can not be added, so the convolution is introduced to adjust the number of 238
channels. 239
1.5 An Optimized DeepLabV3+ Algorithm for Image
240
Segmentation
241
1.5.1 backbone feature extraction network 242
Google proposes MobileNetV2 with the advantages of small size, less computation and 243
other advantages of lightweight aliquot feature extraction network, which is upgraded 244
on the basis of V1, and at the same time is equipped with depth separable convolution, 245
which has a very big advantage in image segmentation on the extraction of object 246
features.Compared with MobileNetV1, the most important feature is the introduction of 247
the Inverted Resblock and Linear Bottlenecks, forming a linear bottleneck residual 248
structure.Inverted Resblockis the inversion of ResNet, in this inverted residual structure, 249
the input low-dimensional first 1×1 convolution uplift, then in the filtering and feature 250
extraction using 3×3 depth separable convolution operation, and finally in the 251
normalization process using 1×1 convolution kernel operation.And Linear Bottlencks is 252
able to prevent normalization, Relu loss of low-dimensional feature extraction accuracy 253
and feature information.The whole MobileNetV2 network structure as well as the 254
March 25, 2025 8/21

structural parameters are shown in Fig (6) and Table (2) below. 255
|                |              | Fig 6. The | structure | of MobileNetV2. |          |     |     |
| -------------- | ------------ | ---------- | --------- | --------------- | -------- | --- | --- |
| Table 2. Model | Architecture | Table      |           |                 |          |     |     |
|                |              | Input      | Operator  | t c             | n Stride |     |     |
2242×3
|     |     |         | Conv2d     | - 32 | 1 2 |     |     |
| --- | --- | ------- | ---------- | ---- | --- | --- | --- |
|     |     | 1122×32 | Bottleneck | 1 16 | 1 1 |     |     |
1122×16
|     |     |        | Bottleneck | 6 24 | 2 2 |     |     |
| --- | --- | ------ | ---------- | ---- | --- | --- | --- |
|     |     | 562×24 | Bottleneck | 6 32 | 3 2 |     |     |
282×32
|     |     |        | Bottleneck | 6 64 | 4 2 |     |     |
| --- | --- | ------ | ---------- | ---- | --- | --- | --- |
|     |     | 142×64 | Bottleneck | 6 96 | 3 1 |     |     |
142×96
|     |     |          | Bottleneck  | 6 160  | 3 2 |     |     |
| --- | --- | -------- | ----------- | ------ | --- | --- | --- |
|     |     | 72×160   | Bottleneck  | 6 320  | 1 1 |     |     |
|     |     | 72×320   | 1×1         |        |     |     |     |
|     |     |          | Conv2d      | - 1280 | 1 1 |     |     |
|     |     | 72×1280  | Avgpool 7×7 | - -    | 1 - |     |     |
|     |     | 1×1×1280 | Conv2d 1×1  | - k    | - - |     |     |
As mentioned above, the original DeepLabV3+algorithm uses the Xception feature 256
|     |     | extraction | network, but | since Xception | is suitable | for industrial-level | image |
| --- | --- | ---------- | ------------ | -------------- | ----------- | -------------------- | ----- |
257
segmentation, it has the following problems: the large number of layers in the network 258
leads to a huge number of parameters, which leads to the uncertainty of the convergence
259
speed of the model during the training process; the feature maps of the network are 260
more complex, and the huge number of parameters is also very large, which leads to a 261
significantly smaller Batch size during the training process.The huge number of
262
| March 25, 2025 |     |     |     |     |     |     | 9/21 |
| -------------- | --- | --- | --- | --- | --- | --- | ---- |

parameters takes up a lot of memory in the calculation, which requires a lot of hardware 263
facilities such as video memory, and also leads to the fact that the Batch size is 264
significantly smaller than that of other networks during the training process, which 265
leads to the fact that the optimization of the model can’t reach the optimal as well as 266
consumes a lot of time during the training, which is not conducive to the development 267
of the excellent performance of the model; the huge number of parameters has a great 268
influence on the weights of the model completed in the training, and the size of the file 269
has a great influence on the weights of the model.The large number of parameters has a 270
great impact on the final weights of the trained model, and the size of the weight file 271
affects the size of the memory of the device that the model needs to occupy, and when 272
the weights are large, the speed of loading the model becomes slower, and the speed of 273
the model also decreases in the prediction process. 274
Compared with the Xception network, the network structure of MobileNetV2 is 275
obviously shallower in depth, which reduces the number of parameters to a large extent, 276
and at the same time, it can obtain more accurate image segmentation results with such 277
a large amount of computation.Under the premise of the same hardware conditions, 278
when training neural networks, using MobileNetV2 can increase the training speed by 279
increasing the Batch size.At the same time, in the case of a small number of parameters, 280
the size of the model weight file trained by MobileNetV2, as well as in the loading of the 281
model, prediction are better than the results of the Xception network, but also for the 282
use of embedded devices, mobile devices to prepare the prerequisites for the use of the 283
device. 284
1.5.2 Optimization of the ASPP Module 285
The convolution rate of the cavity space pyramid pooling module of the cavity 286
convolution was adjusted from the original 6,12,18 to four layers, and the parameters 287
and modified to 4, 8,12,16, which makes the convolution kernel to be able to carry out 288
reasonable feature extraction for different categories of size and dimensions of the target, 289
and ultimately obtain six feature map for fusion, in the 1×1 convolution operation.The 290
improved ASPP module in this paper is shown in Fig (7) below. 291
Fig 7. Comparison of ASPP Before and After Optimization.
1.5.3 Bilinear Interpolation Upsampling 292
Up-sampling, in the process of the entire convolutional neural network model plays a 293
very important role in the model for image feature extraction will be the key 294
information extracted.This extraction process will lead to a reduction in the resolution 295
of the image that is, the image shrinks, and at this point in the up-sampling operation, 296
can restore the size of the image, improve the resolution of the image, the principle of 297
March 25, 2025 10/21

direct filling of the closest value, in general, the role of up-sampling is to make the 298
features of the image resolution is increased in the following way as shown in Fig (8).
299
Fig 8. Upsampling.
Linear interpolation is divided into unilinear interpolation and bilinear interpolation,
300
unilinear interpolation is two points in one direction and on the same line, this line is 301
the linear interpolation function, from the above conditions to find the value of the
302
middle point, which is called linear interpolation.Bilinear interpolation differs in that it 303
extends the numerical variables in the interpolation function in both directions, that is,
304
the two variables are executed once in two different directions of linear interpolation,
305
and the pixel value of the target is determined by using the four real pixel values 306
| around | the target point.This |     | is shown | in Fig (9) | below. |     |     |
| ------ | --------------------- | --- | -------- | ---------- | ------ | --- | --- |
307
| Fig 9. | Bilinear Interpolation. |     |     |     |     |     |     |
| ------ | ----------------------- | --- | --- | --- | --- | --- | --- |
As shown in the figure, given four known points Q =(x ,y ), Q =(x ,y ),
|       |     |       |     |     | 11  | 1 1 12 1 | 2 308 |
| ----- | --- | ----- | --- | --- | --- | -------- | ----- |
| Q =(x | ,y  | Q =(x | ,y  |     |     |          |       |
21 2 1 ), and 22 2 2 ) with their corresponding values, assuming we need to 309
determine the value at point P(x,y) on an unknown function F. Using bilinear 310
interpolation, we first pair the four points and perform linear interpolation in both X
311
and Y directions, obtaining the following values as shown in Eq (7) to Eq (9): 312
|     |        | x −x  |        | x−x    |             |           |     |
| --- | ------ | ----- | ------ | ------ | ----------- | --------- | --- |
|     |        | 2     |        | 1      |             |           |     |
|     | F(R )≈ |       | F(Q )+ |        | F(Q ) where | R =(x,y ) | (7) |
|     | 1      | x −x  | 11     | x −x   | 21          | 1 1       |     |
|     |        | 2 1   |        | 2 1    |             |           |     |
|     |        | x −x  |        | x−x    |             |           |     |
|     | F(R )≈ | 2     | F(Q )+ | 1      | F(Q ) where | R =(x,y ) | (8) |
|     | 2      | x −x  | 12     | x −x   | 22          | 2 2       |     |
|     |        | 2 1   |        | 2 1    |             |           |     |
|     |        |       | y −y   |        | y−y         |           |     |
|     |        | F(P)≈ | 2      | F(R )+ | 1 F(R       | )         | (9) |
|     |        |       |        | 1      |             | 2         |     |
|     |        |       | y −y   |        | y −y        |           |     |
|     |        |       | 2      | 1      | 2 1         |           |     |
After rearrangement, the interpolation formula F(x,y) can be expressed as Eq (10):
313
March 25, 2025 11/21

|     |            |     |     | (x    | −x)(y | −y)  |      | (x−x     | )(y −y)  |     |
| --- | ---------- | --- | --- | ----- | ----- | ---- | ---- | -------- | -------- | --- |
|     |            |     |     | 2     |       | 2    |      | 1        | 2        |     |
|     | F(x,y)≈F(Q |     |     | )     |       |      | +F(Q | )        | +        |     |
|     |            |     | 11  | (x −x | )(y   | −y ) |      | 21 (x −x | )(y −y ) |     |
|     |            |     |     | 2     | 1     | 2 1  |      | 2 1      | 2 1      |     |
(10)
|       |              |     |     | (x             | −x)(y−y | )        |       | (x−x         | )(y−y )      |     |
| ----- | ------------ | --- | --- | -------------- | ------- | -------- | ----- | ------------ | ------------ | --- |
|       |              |     | F(Q | ) 2            |         | 1        | +F(Q  | ) 1          | 1            |     |
|       |              |     | 12  |                |         |          |       | 22           |              |     |
|       |              |     |     | (x 2 −x        | 1 )(y   | 2 −y 1 ) |       | (x 2 −x 1    | )(y 2 −y 1 ) |     |
| 1.5.4 | Optimization |     | of  | the DeepLabV3+ |         |          | Model | Architecture |              | 314 |
DeepLabV3+ is the current top stream in the image segmentation community and its
315
original model structure is shown in Figure 3-5 below.The initial model of Backbone 316
DCNNuses the Xception network model, which consists of a backbone network of 317
convolutional,BN, activation function, pooling, and upsampling layers.The V3+ version
318
consists of two parts –Encoder-Decoder.That is, a decoding module has been added to 319
the third version of DeepLabV3 network to better optimize the results of model
320
segmentation.In the new structure, the size of the encoder output features can be sized 321
by modifying the null rate of the null convolution.Also DeepLabV3+ does not extend 322
the Conditional Random Field (CRF) structure, but chooses Decoder to increase the
323
results of the network for image edge segmentation and improve the segmentation 324
| accuracy | of  | the whole | network. |     |     |     |     |     |     |     |
| -------- | --- | --------- | -------- | --- | --- | --- | --- | --- | --- | --- |
325
In the Encoder module, serial convolution is used in the backbone MobileNetV2, the
326
initial input image will be passed into the Decoder and parallel convolution with 327
different results obtained during feature extraction respectively, using different null rates
328
of the null convolution combined with the pyramid pooling module for the deeper level 329
of neural network modeling and merged and in this way the feature is reduced using
330
| 1×1 hidden |     | layer and | passed | into | Decoder | section. |     |     |     |     |
| ---------- | --- | --------- | ------ | ---- | ------- | -------- | --- | --- | --- | --- |
331
In the Decoder module,the operation is performed on two significant features from 332
different sources, one is the less advanced features directly passed out by DCNN, in
333
order to prevent the advanced features with advanced features after the spatial null 334
pyramid module from being weakened, here a 1×1 ordinary convolution to compress
335
the features that are not so advanced, the second is the features obtained by the first
336
4-fold bilinear interpolation upsampling operation on the advanced features output from 337
the ASPP optimized by this paper with the null rate of 4, 8,12,16, the Encoder will
338
These two features are intermingled with each other in a Concat manner for this 339
multiscale common features, the fused universal features use 3×3 feature vectors and 340
the second 4-fold up-sampling method, after the output stream with the original image
341
| size is | consistent | with | the | predicted | segmented |     | image. |     |     | 342 |
| ------- | ---------- | ---- | --- | --------- | --------- | --- | ------ | --- | --- | --- |
In this paper optimized in DeepLabV3+ network, the activation function used is a
343
linear rectifier function (Relu), due to the lack of communicative expressiveness of the 344
linear model, while the activation uses the function as a constructor of the connections 345
between each network layer, its multiple functions are introduced to the nonlinear main
346
factors, rescuing the problems that can not be solved by the structure of the linear 347
model. Relu function can be commonly understood as taking the maximum value
348
function between the input data x and 0. Its advantage is that the convergence speed is
349
greater than the same type of activation function, its mathematical expression Eq (11) 350
| is shown | below, | Relu6 | is chosen |     | as the | activation | function | in this | paper. |     |
| -------- | ------ | ----- | --------- | --- | ------ | ---------- | -------- | ------- | ------ | --- |
351
|     |     |     |     |     |       | 0,  | x<0 |     |      |     |
| --- | --- | --- | --- | --- | ----- | --- | --- | --- | ---- | --- |
|     |     |     |     |     | f(x)= |     |     |     | (11) |     |
|     |     |     |     |     |       | (x, | x>0 |     |      |     |
The architectural comparison of DeepLabV3+ network before and after optimization 352
| is shown | in  | Fig (10) | and Fig | (11) |     |     |     |     |     |     |
| -------- | --- | -------- | ------- | ---- | --- | --- | --- | --- | --- | --- |
353
March 25, 2025 12/21

| Fig 10. Architecture | of Original     | DeepLabV3+       | Network. |     |
| -------------------- | --------------- | ---------------- | -------- | --- |
| Fig 11. Architecture | of Original     | MoEMA-DeepLabV3+ | Network. |     |
| 1.5.5 Learning       | Rate Adjustment |                  |          |     |
354
In the training process, the learning rate is an indispensable parameter, the rate of 355
change of the loss function, the convergence speed of a model are mastered by the
356
learning rate, the learning rate of appropriate adjustment can effectively improve the 357
| performance | of model training. |     |     |     |
| ----------- | ------------------ | --- | --- | --- |
358
In this paper, the way to adjust the learning rate is to utilize the Callback class
359
included in the Keras library for deep learning to accomplish exponential decay, which 360
means that as the exponential function continues to decline, the learning rate will also
361
below,Decayrate
| decline.Eq | (12) is shown          | denotes     | the decay coefficient. | 362  |
| ---------- | ---------------------- | ----------- | ---------------------- | ---- |
|            | Learning rate=Learning | rate ×Decay | rateglobalepoch        | (12) |
init
March 25, 2025 13/21

1.6 Quantitative Evaluation Metrics
363
1.6.1 Model Training Loss Function 364
During the model training process, we need some kind of method to positively evaluate 365
the performance of the trained model, the two methods are using the loss function to 366
represent the gap between the predicted value and the actual value, thus adjusting the 367
learning rate of the training.The optimized DeepLabV3+ network also optimizes the 368
loss function used by DeepLabv3+, which is optimized to consist of two parts: the 369
cross-entropy loss function and the Dice Loss. 370
This type of cross-entropy loss function is usually used for class differentiation 371
problems such as binary differentiation or multiple differentiation, i.e., when an image 372
segmentation network uses Softmax to categorize pixels in the form shown in Eq (13), 373
where x denotes the sample, andyi denotes the true value off(xi)denotes the predicted 374
value and n denotes the total number of samples.The cross-entropy loss function can 375
better adjust the model prediction value, and the speed of updating the weights can be 376
flexibly adjusted with the size of the error, big fast and small slow, so as to better 377
improve the accuracy of the model. 378
n
1
CEL =− [yilog(f(xi))+(1−yi)log(1−f(xi))] (13)
n
i=1
X
Dice Loss as an evaluation index of image segmentation as Loss. Dice coefficient is a 379
kind of function for the comparison of the similarity of two sample sets, and its value 380
ranges from 0 to 1. When Dice loss=1-Dice, the smaller the value is the effect The 381
smaller the value, the more significant the effect is.The Dice Loss formula is shown in 382
Eq (14), the |X ∩Y| is the intersection of X and Y. |X| and |Y| denote the number of 383
elements in X and Y, respectively. 384
2|X ∩Y|
Dice =1− (14)
Loss |X|+|Y|
1.6.2 Model Evaluation Metrics and Computation 385
In order to evaluate the effect of image segmentation achieved by the training out of 386
this project, this paper evaluates this aspect in the Confusion Matrix (Confusion 387
Matrix) basis as well as the evaluation indexes such as the parameters required for 388
model training to comprehensively evaluate this experiment. 389
Confusion matrix is often used in the evaluation method of image classification 390
results, which can reflect the segmentation results better or worse intuitively, where the 391
binary confusion matrix is shown in the following Table (3). Assuming that there are 392
n+1 classes in the dataset of image segmentation (including n target classes and 1 393
empty class or background class, which is not counted in the calculation), False Positive 394
means that the one that is detected as correct in fact should not be detected (i.e., the 395
prediction is wrong), and True Positive means that the one that is detected as correct is 396
in fact correct (i.e., the result of the prediction is correct),True Negative indicates that 397
an incorrect category was detected as correct (i.e., the background was predicted), and 398
False Negative indicates that the result of an incorrect category was detected as correct. 399
Table 3. Binary Classification Confusion Matrix
Predict/Actual Positive Negative
Positive True Positive (TP) False Negative (FN)
Negative False Positive (FP) True Negative (TN)
March 25, 2025 14/21

In this paper, Mean Intersection Over Union(MIoU), Mean Pixel Accuracy-MPA), 400
| Precision, | and Recall | as evaluation | metrics. |     |     |     |     |
| ---------- | ---------- | ------------- | -------- | --- | --- | --- | --- |
401
Mean Intersection Over Union (MIoU).In image segmentation, there is a set of real 402
values of the markers where the original image is located, and a set of predicted values 403
| of the markers | of the | image segmentation |     | by a | trained model, | and the Mean |     |
| -------------- | ------ | ------------------ | --- | ---- | -------------- | ------------ | --- |
404
Intersection Over Union (MIoU) ratio is the ratio of the intersection and concatenation 405
of these two sets, which is the MIoU averaged over the corresponding ratios in each
406
| category. | the Eq (15) | is as follows.) | is  | as follows. |     |     |     |
| --------- | ----------- | --------------- | --- | ----------- | --- | --- | --- |
407
n
|     |     |       | 1   |          | TP  |      |     |
| --- | --- | ----- | --- | -------- | --- | ---- | --- |
|     |     | MIoU= |     |          |     | (15) |     |
|     |     |       | n+1 | TP+FN+FP |     |      |     |
i=0
X
Mean Pixel Accuracy (MPA).That is, first the ratio of the sum of correctly labeled 408
categories in each class to the sum of the total actual categories, which are measured in
409
pixels, is calculated.Finally, the average of this value across all classes is calculated, and 410
| Eq (16) | is given below. |     |     |     |     |     | 411 |
| ------- | --------------- | --- | --- | --- | --- | --- | --- |
n
|     |     |      | 1   |             | TP+TN |      |     |
| --- | --- | ---- | --- | ----------- | ----- | ---- | --- |
|     |     | MPA= |     |             |       | (16) |     |
|     |     |      | n+1 | TP+TN+FP+FN |       |      |     |
i=1
X
Precision (Precision) indicates how much probability is there that out of all the
412
result samples that are correct in the detection range, the probability that they are 413
| correct in | the true, Eq | (17) is | as follows. |     |     |     |     |
| ---------- | ------------ | ------- | ----------- | --- | --- | --- | --- |
414
TP
|     |     |     | Precision= |     |     | (17) |     |
| --- | --- | --- | ---------- | --- | --- | ---- | --- |
TP+FP
Recall indicates the proportion of samples that should have been predicted as correct 415
out of the total number of predicted samples in the test set, and Eq (18) is as follows.
416
TP
|     |     |     | Recall= |     |     | (18) |     |
| --- | --- | --- | ------- | --- | --- | ---- | --- |
TP+FN
2 Results
417
| 2.1 Methodology |     | and | Experimental |     | Design |     |     |
| --------------- | --- | --- | ------------ | --- | ------ | --- | --- |
418
In this paper, we use DeepLabV3+ algorithmic model to divide the PASCAL-VOC
419
dataset in a random 9:1 ratio under the backbone network as Xception, MobileNetV2, 420
and the series of improved algorithms proposed in this paper in Chapter 3 to obtain the
421
training set and test set for this training set and test set for this experiment.Then 422
several network models mentioned in this paper are trained and test segmentation is 423
performed to obtain the image segmentation results, and each network model is
424
evaluated and analyzed by using the evaluation metrics proposed in this paper for the 425
| models.The | specific implementation |     | idea | is shown | in Fig (12). |     |     |
| ---------- | ----------------------- | --- | ---- | -------- | ------------ | --- | --- |
426
| 2.2 Dataset | Overview |     |     |     |     |     |     |
| ----------- | -------- | --- | --- | --- | --- | --- | --- |
427
The dataset used in this project is the PASCAL-VOC image segmentation dataset
428
provided in the Computer Vision Challenge, which is considered one of the most 429
authoritative datasets by various researchers in the field of computer vision.This dataset
430
contains multiple categories of physical objects in a real scene for a total of four major 431
categories,20 subcategories of objects and one background category totaling 21 432
| categories, | the specific | categories | are shown | in  | Table (4) below. |     |     |
| ----------- | ------------ | ---------- | --------- | --- | ---------------- | --- | --- |
433
March 25, 2025 15/21

|     | Fig 12. Experiment |     | idea | diagram. |     |
| --- | ------------------ | --- | ---- | -------- | --- |
Table 4. Dataset Category Overview
| Main Object | Subclass   |               |             |                      |                  |
| ----------- | ---------- | ------------- | ----------- | -------------------- | ---------------- |
| B-ground    | -          |               |             |                      |                  |
| Person      | person     |               |             |                      |                  |
| Animal      | bird, cat, | cow,          | dog, horse, | sheep                |                  |
| Vehicle     | aeroplane, | bicycle,      | boat,       | bus, car, motorbike, | train            |
| Indoor      | bottle,    | chair, dining | table,      | potted plant,        | sofa, TV/monitor |
This dataset comprises 17,125 three-channel images of varying dimensions, suitable 434
for multiple computer vision tasks including object detection and image segmentation.
435
For image segmentation, each image is accompanied by a corresponding label map
436
where object contours are delineated. Each pixel in the label map is assigned a class 437
identifier (1,2,3,4,5,...,n), representing its category membership. The segmentation
438
results are visualized using a distinct color mapping for each class. 439
The VOC format dataset in this paper consists of two parts, one training the
440
original images, which are stored in the JPEG Images folder, and the other part is the
441
labeled Segmentation Class folder, which contains gray scale or 8-bit color maps 442
corresponding to all the images in the format PNG .Meanwhile, the specification of each
443
image is [height, width, 3] and the specification of the label is [height, width].The task 444
of image segmentation in this paper is to categorize each pixel point of each image, and
445
finally, the final training result is obtained by comparing the probability of the
446
predicted category for each pixel point with the label for the model. 447
|     | 2.3 Data | Preprocessing |     | and | Augmentation |
| --- | -------- | ------------- | --- | --- | ------------ |
448
Due to the limited number of datasets, and the depth separable convolutional training
449
parameters used in this paper, the trained model often may appear overfitting.In this
450
paper, in the process of this experiment, in order to have a better extraction of image 451
features of the neural network, to prevent the training of the model on the training set
452
March 25, 2025 16/21

to appear ”rote” effect and for the test set and future projects in the image of the 453
”unfamiliar” situation, in the experiment Before the training starts, the incoming 454
images are preprocessed, and the input data are randomly enhanced by random data 455
enhancement functions, such as image aspect distortion, image scaling, image flipping, 456
color gamut change, and so on, so as to increase the features of the data set in different 457
situations through this simulation to generalize the model, thus preventing the model 458
from overfitting. 459
2.4 Implementation Details/Hyperparameter Settings
460
In order to prevent poor hardware performance, this paper divides the whole training 461
process into two parts: a freezing phase and an unfreezing phase.This freezing and 462
unfreezing training method uses the idea of transfer learning, if the neural network is 463
trained from 0, due to the weights of the random feature extraction effect is not good, 464
the trained model will be very poor.In Xception as well as MobileNet official have part 465
of the pre-training weights, the use of pre-training weights training in the beginning can 466
be extracted to the effect of good features. 467
Therefore, in this paper, the backbone of the model is frozen in the freezing phase, 468
and the pre-training weights are used for training, at this time, the model occupies less 469
memory, the training time is short, and more resources are reserved for training the 470
network parameters used in the later parts of the network.When the model is unfrozen 471
after 50 Batch Size training, at this time the trunk of the model is not frozen, feature 472
extraction network, network parameters change. 473
During the first part, i.e., the freezing phase, the initial learning rate settings for the 474
backbone networks as Xception and MobileNetV2 are divided into 3e−4 and 5e−4, 475
the Batch Size is 8 and 4, respectively, and the number of iterations is 50; during 476
unfreezing training, the initial learning rate settings of the backbone network for 477
Xception and MobileNetV2 are divided into 1e−5 and 5e−5, the Batch Size is 4 and 2, 478
and the number of iterations is 5 are 4 and 2, and the number of iterations is 50.The 479
whole training process saves the training model once every two iterations for a total of 480
100 iterations, using exponential descent to adjust the learning rate.At the same time, 481
this paper uses EarlyStopping to judge the training process, which is used to judge that 482
the model basically converges and stops training when the Val loss does not decline for 483
many times. 484
2.5 Experimental Results
485
The data of this test model has 1449 photos, on which the use of the backbone network 486
for Xception, MobileNetV2 and this paper in the third chapter of the proposed series of 487
improved algorithms under the image segmentation validation, the three networks 488
trained model effect using the test set of segmentation effects are as follows Fig shows. 489
Table (5) presents the IoU values for different object categories across Xception, 490
MobileNetV2, and our proposed method. 491
The quantitative performance evaluation results using the previously defined metrics 492
are summarized in Table (6). 493
2.6 Performance Analysis and Discussion
494
From the results of 4 .3.1, it can be concluded that among the 21 categories (as shows in 495
Figure (13), the B-ground has the highest MIoU, while the bicycle category has the 496
lowest MIoU. In addition, in the proposed method, the MIoU is improved compared to 497
the other two models.The number of Xception parameters is far more than the other 498
models in the experiments, and by calculation, the value of the method in this paper is 499
March 25, 2025 17/21

Fig 13. Test results of different models.
better than the other models in several evaluation metrics. Through the effect of 500
training the model before and after optimization, the model before optimization for the 501
segmentation of the image there is the phenomenon of misjudgment, multi-judgment, 502
for the edge of the division is not precise enough, compared to the optimized model, in 503
all types of data have a better improvement, for the small target can also be better to 504
extract the edge of the target object contour.Optimization of the existing DeepLabV3+ 505
algorithm can not only reduce the number of parameters of the model, so that the goal 506
of model lightweight can be achieved, but also ensure that the convolutional neural 507
network to complete the feature extraction efficiently, improve the computational 508
performance of the model. 509
This chapter describes in detail the whole experimental process from the 510
pre-preparation to the experiments to the final experimental results analysis, through 511
March 25, 2025 18/21

Table 5. IoU Values for Different Objects Across Network Architectures
|                      |             | Object     | Xception     | MobileNetV2 |          | Proposed    | Method |       |
| -------------------- | ----------- | ---------- | ------------ | ----------- | -------- | ----------- | ------ | ----- |
|                      |             | B-ground   | 0.93         | 0.95        |          | 0.97        |        |       |
|                      |             | aeroplane  | 0.83         | 0.88        |          | 0.91        |        |       |
|                      |             | bicycle    | 0.38         | 0.48        |          | 0.48        |        |       |
|                      |             | bird       | 0.81         | 0.88        |          | 0.93        |        |       |
|                      |             | boat       | 0.59         | 0.72        |          | 0.80        |        |       |
|                      |             | bottle     | 0.71         | 0.80        |          | 0.89        |        |       |
|                      |             | bus        | 0.92         | 0.96        |          | 0.96        |        |       |
|                      |             | car        | 0.84         | 0.91        |          | 0.94        |        |       |
|                      |             | cat        | 0.87         | 0.93        |          | 0.96        |        |       |
|                      |             | chair      | 0.36         | 0.52        |          | 0.69        |        |       |
|                      |             | cow        | 0.77         | 0.86        |          | 0.96        |        |       |
|                      |             | dining     | table 0.46   | 0.53        |          | 0.81        |        |       |
|                      |             | dog        | 0.79         | 0.91        |          | 0.94        |        |       |
|                      |             | horse      | 0.81         | 0.83        |          | 0.94        |        |       |
|                      |             | motorbike  | 0.82         | 0.90        |          | 0.92        |        |       |
|                      |             | person     | 0.82         | 0.88        |          | 0.90        |        |       |
|                      |             | potted     | plant 0.58   | 0.68        |          | 0.75        |        |       |
|                      |             | sheep      | 0.78         | 0.79        |          | 0.95        |        |       |
|                      |             | sofa       | 0.48         | 0.65        |          | 0.80        |        |       |
|                      |             | train      | 0.86         | 0.90        |          | 0.94        |        |       |
|                      |             | TV/monitor | 0.66         | 0.74        |          | 0.86        |        |       |
| Table 6. Performance |             | Evaluation | of Different | Models      |          |             |        |       |
|                      | Model       |            | Parameters   | MIoU/%      | Recall/% | Precision/% |        | MPA/% |
|                      | Xception    |            | 41,055,413   | 71.70       | 83.17    | 82.91       |        | 83.17 |
|                      | MobileNetV2 |            | 2,719,813    | 79.44       | 85.80    | 90.99       |        | 85.80 |
|                      | Proposed    | Method     | 2,788,869    | 87.15       | 93.26    | 92.86       |        | 93.26 |
the method of controlling variables, the training test of each model, through the
512
experiments to prove that, this paper’s proposed model based on the improved 513
DeepLabV3+ image segmentation algorithm in the role of the PASCAL VOC dataset, 514
and the indexes of the experimental models reach the optimum, which is reflected in the
515
fact that not only the parameters are much smaller than the original Xception network, 516
but its average intersection and merger ratio, average pixel accuracy, prediction rate,
517
|     |     |     | and recall | rate reach 87.15 |     |     |     |     |
| --- | --- | --- | ---------- | ---------------- | --- | --- | --- | --- |
518
3 Conclusion
519
|     |     |     | In this study, | an improved | DeepLabV3+ | image | segmentation | framework |
| --- | --- | --- | -------------- | ----------- | ---------- | ----- | ------------ | --------- |
520
(MoEMA-DeepLabV3+) based on residual context module (EMA) is proposed.The 521
approach works through three key innovations: the introduction of lightweight
522
MobileNetV2 as the backbone network, the design of a novel EMA module to enhance 523
the edge feature extraction capability, and the optimization of the ASPP module
524
structure.Meanwhile, a composite loss function of cross-entropy loss and Dice coefficient
525
is used to further enhance the model performance.The experimental results show that 526
the proposed method achieves an average cross-merge ratio (mIoU) of 87.15%, an
527
average pixel accuracy of 83.17%, and a prediction rate of 82.91% on the PASCAL VOC 528
| March 25, 2025 |     |     |     |     |     |     |     | 19/21 |
| -------------- | --- | --- | --- | --- | --- | --- | --- | ----- |

dataset, which outperforms the existing mainstream methods.Especially in terms of 529
computational efficiency, the number of model parameters and inference time are 530
significantly reduced by the lightweight design, while the introduction of the EMA 531
module effectively improves the segmentation accuracy of the edge region, providing a 532
more practical solution for practical application scenarios.However, there are still some 533
directions worthy of further exploration in this study: (1) there is still room for 534
improvement in domain-specific fine modeling, especially when dealing with the subtle 535
differences of similar targets; (2) the segmentation accuracy of complex edge scenes, 536
although improved by the EMA module, still has room for optimization in certain 537
challenging scenarios, which may require further optimization of the null convolution 538
strategy of the ASPP module; (3) the segmentation accuracy of complex edge scenes, 539
although improved by the EMA module, still has room for optimization in certain 540
challenging scenarios, which may need to be further optimization; (3) the introduction 541
of the attention mechanism may provide a new breakthrough to improve the model 542
performance.Future research will focus on addressing these challenges with a view to 543
developing more efficient and accurate image segmentation algorithms.Overall, this 544
study provides a new technical paradigm for lightweight semantic segmentation, which 545
is important for promoting the practical application of computer vision technology in 546
resource-constrained scenarios. 547
4 Supporting information
548
S1 Text. Project Funding. This work was supported by the special areas of 549
general universities in Guangdong Province (manufacturing of high-end equipment 550
2022ZDZX3061). Research on key techniques of speaker recognition based on deep 551
learning and attention mechanism (2022KTSCX258). Guangdong Province Ordinary 552
University Innovation Team Project (Natural Sciences 2023KCXTD065), Intelligent 553
Manufacturing Technology and Equipment Research and Development Innovation Team. 554
5 Acknowledgments
555
This work was supported by the special areas of general universities in Guangdong 556
Province (project numbers: 2022ZDZX3061, 2022KTSCX258, 2023KCXTD065). 557
The datasets used and/or analysed during the current study available from the 558
corresponding author on reasonable request. 559
References
1. Lu Y. Artificial intelligence: a survey on evolution, models, applications and
future trends. J Manag Anal. 2019 Jan;6(1):1–29.
2. Go´mez-Romero J, Serrano MA, Patricio MA, Garc´ıa J, Molina JM.
Context-based scene recognition from visual data in smart homes: an information
fusion approach. Pers Ubiquit Comput. 2012 Aug;16(8):835–857.
3. Sun Y, Miao L, Zhao Z, Zhang H, Niu X. An efficient and automated image
preprocessing using semantic segmentation for improving the 3D reconstruction
of soybean plants at the vegetative stage. Agronomy. 2023 Sep;13(9):2388.
4. Chen LC, Papandreou G, Kokkinos I, Murphy K, Yuille AL. Deeplab: Semantic
image segmentation with deep convolutional nets, atrous convolution, and fully
connected crfs. IEEE Trans Pattern Anal Mach Intell. 2017 Apr;40(4):834–848.
March 25, 2025 20/21

5. Wang Y, Sun S, Yu J, Yu W, Xiao J. Skin lesion segmentation using atrous
| convolution | via | DeepLab | V3. arXiv. | 2018 | Jul:1807.08891. |     |     |
| ----------- | --- | ------- | ---------- | ---- | --------------- | --- | --- |
6. Chollet F. Xception: Deep learning with depthwise separable convolutions. Proc
| IEEE Conf      | Comput  | Vis      | Pattern         | Recognit. | 2017       | Jul:1251–1258. |          |
| -------------- | ------- | -------- | --------------- | --------- | ---------- | -------------- | -------- |
| 7. Targ S,     | Almeida | D, Lyman | K.              | Resnet    | in resnet: | Generalizing   | residual |
| architectures. | arXiv.  | 2016     | Mar:1603.08029. |           |            |                |          |
8. Xia X, Xu C, Nan B. Inception-v3 for flower classification. Int Conf Image Vis
| Comput. | 2017 Jun:783–787. |     |     |     |     |     |     |
| ------- | ----------------- | --- | --- | --- | --- | --- | --- |
9. Sandler M, Howard A, Zhu M, Zhmoginov A, Chen L, Zhang X. Mobilenetv2:
Inverted residuals and linear bottlenecks. Proc IEEE Conf Comput Vis Pattern
| Recognit. | 2018 | Jun;4510–4520. |     |     |     |     |     |
| --------- | ---- | -------------- | --- | --- | --- | --- | --- |
10. Xiao L, Hu X, Chen Y, Liu J, Zhao H. Multi-head self-attention based gated
graph convolutional networks for aspect-based sentiment classification. Multimed
| Tools Appl. | 2022 | Dec:1–20. |     |     |     |     |     |
| ----------- | ---- | --------- | --- | --- | --- | --- | --- |
11. Kheradmandi N, Mehranfar V. A critical review and comparative study on image
segmentation-based techniques for pavement crack detection. Constr Build Mater.
2022 Apr;321:126162.
12. Cleveland WS, Grosse E. Computational methods for local regression. Stat
| Comput. | 1991 Jun;1(1):47–62. |     |     |     |     |     |     |
| ------- | -------------------- | --- | --- | --- | --- | --- | --- |
13. Howard AG. Mobilenets: Efficient convolutional neural networks for mobile
| vision applications. |     | arXiv | preprint | arXiv:1704.04861. |     | 2017. |     |
| -------------------- | --- | ----- | -------- | ----------------- | --- | ----- | --- |
14. Zhao H, Shi J, Qi X, Wang X, Jia J. Pyramid scene parsing network. Proc IEEE
| Conf Comput | Vis | Pattern | Recognit. | 2017 | Jun;2881–2890. |     |     |
| ----------- | --- | ------- | --------- | ---- | -------------- | --- | --- |
15. Mehta S, Rastegari M, Caspi A, Shapiro L, Hajishirzi H. ESPNet: Efficient
spatial pyramid of dilated convolutions for semantic segmentation. Proc Eur Conf
| Comput | Vis. 2018 | Sep;552–568. |     |     |     |     |     |
| ------ | --------- | ------------ | --- | --- | --- | --- | --- |
March 25, 2025 21/21

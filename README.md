# 231342 การเรียนรู้เชิงลึก (Deep Learning)

สื่อการสอนและ Jupyter notebook ประกอบรายวิชา 231342 การเรียนรู้เชิงลึก
คณะเทคโนโลยีสารสนเทศและการสื่อสาร มหาวิทยาลัยพะเยา

ทุก notebook ออกแบบให้รันบน Google Colab (GPU T4) ด้วย TensorFlow / Keras 3

## สรุปเนื้อหาแต่ละบท

| บท | หัวข้อ | ชุดข้อมูล | Lecture | Lab |
|:--|:--|:--|:--|:--|
| 1 | Deep Learning: พื้นฐานโครงข่ายประสาทเทียม | บ้าน 12 หลัง, บ้าน 600 หลัง (ข้อมูลสมมติ) | [PDF](Slide/pdf/%E0%B8%9A%E0%B8%97%E0%B8%97%E0%B8%B5%E0%B9%88%201%20Deep%20Learning%20%E0%B8%9E%E0%B8%B7%E0%B9%89%E0%B8%99%E0%B8%90%E0%B8%B2%E0%B8%99%E0%B9%82%E0%B8%84%E0%B8%A3%E0%B8%87%E0%B8%82%E0%B9%88%E0%B8%B2%E0%B8%A2%E0%B8%9B%E0%B8%A3%E0%B8%B0%E0%B8%AA%E0%B8%B2%E0%B8%97%E0%B9%80%E0%B8%97%E0%B8%B5%E0%B8%A2%E0%B8%A1%20v5.pdf) | house_outlier<br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch01/chapter1_house_outlier.ipynb)<br>house600_forecast<br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch01/chapter1_house600_forecast.ipynb) |
| 2 | Image Classification: ConvNet | MNIST, Dogs vs Cats (1,000 / 500 / 1,000 ภาพ) | [PDF](Slide/pdf/%E0%B8%9A%E0%B8%97%E0%B8%97%E0%B8%B5%E0%B9%88%202%20Image%20Classification%20with%20ConvNet.pdf) | part1_mnist_convnet<br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch02/chapter2_part1_mnist_convnet.ipynb)<br>part2_dogs_vs_cats<br>[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch02/chapter2_part2_dogs_vs_cats.ipynb) |
| 3A | ConvNet ขั้นสูง: สถาปัตยกรรมสมัยใหม่และการอ่านใจโมเดล | Dogs vs Cats | [PDF](Slide/pdf/%E0%B8%9A%E0%B8%97%E0%B8%97%E0%B8%B5%E0%B9%88%203A%20ConvNet%20%E0%B8%82%E0%B8%B1%E0%B9%89%E0%B8%99%E0%B8%AA%E0%B8%B9%E0%B8%87.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch03/chapter3A_modern_convnets_v2.ipynb) |
| 3B | ไปไกลกว่าการจำแนก: Detection และ Segmentation | Oxford-IIIT Pet | [PDF](Slide/pdf/%E0%B8%9A%E0%B8%97%E0%B8%97%E0%B8%B5%E0%B9%88%203B%20Detection%20%E0%B9%81%E0%B8%A5%E0%B8%B0%20Segmentation.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch03/chapter3B_segmentation.ipynb) |
| 4A | อนุกรมเวลา: พยากรณ์อุณหภูมิด้วย RNN และ LSTM | Jena Climate | [PDF](Slide/pdf/%E0%B8%9A%E0%B8%97%E0%B8%97%E0%B8%B5%E0%B9%88%204A%20%E0%B8%AD%E0%B8%99%E0%B8%B8%E0%B8%81%E0%B8%A3%E0%B8%A1%E0%B9%80%E0%B8%A7%E0%B8%A5%E0%B8%B2.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch04/chapter4A_timeseries_v3.ipynb) |
| 4B | Attention และ Transformer บนข้อมูล Jena ชุดเดิม | Jena Climate | [PDF](Slide/pdf/%E0%B8%9A%E0%B8%97%E0%B8%97%E0%B8%B5%E0%B9%88%204B%20Attention%20%E0%B9%81%E0%B8%A5%E0%B8%B0%20Transformer.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch04/chapter4B_attention_transformer.ipynb) |
| 5A | Autoencoder | Fashion-MNIST, ECG5000, Jena Climate (ข้อเสริม) | [PDF](Slide/pdf/%E0%B8%9A%E0%B8%97%E0%B8%97%E0%B8%B5%E0%B9%88%205A%20Autoencoder.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch05/chapter5A_autoencoder.ipynb) |
| 5B | VAE, GAN และ diffusion | Fashion-MNIST | [PDF](Slide/pdf/%E0%B8%9A%E0%B8%97%E0%B8%97%E0%B8%B5%E0%B9%88%205B%20VAE%2C%20GAN%20%E0%B9%81%E0%B8%A5%E0%B8%B0%20Diffusion.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch05/chapter5B_generative.ipynb) |
| 6 | Reinforcement learning: Q-learning และ DQN | FrozenLake 4×4 (ลื่น), CartPole-v1 (Gymnasium) | [PDF](Slide/pdf/%E0%B8%9A%E0%B8%97%E0%B8%97%E0%B8%B5%E0%B9%88%206%20Reinforcement%20learning%20%28Q-learning%20%E0%B9%81%E0%B8%A5%E0%B8%B0%20DQN%29.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch06/chapter6_rl.ipynb) |

ปุ่ม Open In Colab เปิด notebook จาก GitHub บน Colab โดยตรง (ตั้ง Runtime เป็น GPU) ทุก notebook มีปุ่มนี้และลิงก์กลับมา README ที่เซลล์บนสุด · ไฟล์ข้อมูลและ checkpoint (`.csv`, `*_ckpt.zip`, `fine_tuning.keras`) ต้องอัปโหลดขึ้น Colab เองก่อนรัน เพราะ `.keras` และ `*_ckpt.zip` ไม่ได้อยู่ใน repository

ภาพสรุป: [Deep Learning Algorithm Cheat Sheet](Slide/images/Deep%20Learning%20Algorithm%20Cheat%20Sheet.jpeg) · [Deep Learning Notes](Slide/images/Deep%20Learning%20Notes.jpeg) · [Q-Learning สำหรับเด็ก](Slide/images/Q-Learning%20%E0%B8%AA%E0%B8%B3%E0%B8%AB%E0%B8%A3%E0%B8%B1%E0%B8%9A%E0%B9%80%E0%B8%94%E0%B9%87%E0%B8%81.jpeg)

ไฟล์ต้นฉบับ PowerPoint (`.pptx`) ไม่ได้อัปโหลดขึ้น repository (อยู่ใน `.gitignore`) ให้ใช้ไฟล์ PDF แทน

### รายละเอียดแต่ละบท

#### บท 1 · Deep Learning: พื้นฐานโครงข่ายประสาทเทียม

**เนื้อหาหลัก**

- Linear Regression และ MSE
- ผลของ outlier
- Multiple Linear Regression (MLR)
- การปรับสเกล (Z-score) กับ Gradient Descent
- นิวรอน ชั้นซ่อน และ ReLU
- learning rate, batch, optimizer
- แบ่ง Train / Val / Test
- Regularization (L1/L2, dropout, early stopping)

**Lab**

- `chapter1_house_outlier.ipynb` · [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch01/chapter1_house_outlier.ipynb)
- `chapter1_house600_forecast.ipynb` · [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch01/chapter1_house600_forecast.ipynb)

**ไฟล์ที่เกี่ยวข้อง**

- [`house12.csv`](code/ch01/house12.csv)
- [`house600.csv`](code/ch01/house600.csv)

#### บท 2 · Image Classification: ConvNet

**เนื้อหาหลัก**

- Convolution, padding, stride, pooling
- ConvNet เทียบ Dense
- data augmentation, dropout
- feature extraction และ fine-tuning ด้วย VGG16

**Lab**

- `chapter2_part1_mnist_convnet.ipynb` · [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch02/chapter2_part1_mnist_convnet.ipynb)
- `chapter2_part2_dogs_vs_cats.ipynb` · [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch02/chapter2_part2_dogs_vs_cats.ipynb)

**ไฟล์ที่เกี่ยวข้อง**

- `kaggle.json` (API token สำหรับดาวน์โหลด Dogs vs Cats)
- `fine_tuning.keras` (ใช้ต่อในบทที่ 3A)

#### บท 3A · ConvNet ขั้นสูง: สถาปัตยกรรมสมัยใหม่และการอ่านใจโมเดล

**เนื้อหาหลัก**

- Residual connection, BatchNormalization, SeparableConv2D
- mini-Xception
- activation ชั้นกลาง, filter visualization
- Grad-CAM
- รายงานผล 3 Seed (ค่าเฉลี่ย ± SD)

**Lab**

- `chapter3A_modern_convnets_v2.ipynb` · [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch03/chapter3A_modern_convnets_v2.ipynb)

**ไฟล์ที่เกี่ยวข้อง**

- [`results_ch3a.json`](code/ch03/results_ch3a.json)
- [`wrong_predictions.json`](code/ch03/wrong_predictions.json)
- [`ch3a_outputs.zip`](code/ch03/ch3a_outputs.zip)
- ต้องใช้ `fine_tuning.keras` จากบทที่ 2

#### บท 3B · ไปไกลกว่าการจำแนก: Detection และ Segmentation

**เนื้อหาหลัก**

- Classification / Detection / Segmentation
- IoU ของกล่อง, anchor, NMS, แนวคิด YOLO
- U-Net แบบย่อ และผลของ skip connection
- mean IoU และกับดักของ pixel accuracy

**Lab**

- `chapter3B_segmentation.ipynb` · [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch03/chapter3B_segmentation.ipynb)

**ไฟล์ที่เกี่ยวข้อง**

- [`results_ch3b.json`](code/ch03/results_ch3b.json)
- [`ch3b_results.zip`](code/ch03/ch3b_results.zip)
- `ch3b_ckpt.zip`

#### บท 4A · อนุกรมเวลา: พยากรณ์อุณหภูมิด้วย RNN และ LSTM

**เนื้อหาหลัก**

- แบ่งข้อมูลตามเวลา
- `timeseries_dataset_from_array`
- baseline สามัญสำนึก
- Dense, Conv1D, SimpleRNN, LSTM, GRU
- recurrent dropout, stacking, bidirectional
- ข้อ 11 ปรับการเตรียมข้อมูล (ทายส่วนต่าง, sin/cos เวลา, ลมเป็นเวกเตอร์)

**Lab**

- `chapter4A_timeseries_v3.ipynb` · [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch04/chapter4A_timeseries_v3.ipynb)

**ไฟล์ที่เกี่ยวข้อง**

- [`ch4a_results.zip`](code/ch04/ch4a_results.zip)
- `ch4a_ckpt.zip`

#### บท 4B · Attention และ Transformer บนข้อมูล Jena ชุดเดิม

**เนื้อหาหลัก**

- ข้อจำกัดของ RNN
- scaled dot-product attention (คำนวณมือ 3 จุด)
- multi-head attention
- positional encoding แบบ sin/cos และแบบเรียนรู้เอง
- Transformer encoder block
- patching แบบ PatchTST
- attention map

**Lab**

- `chapter4B_attention_transformer.ipynb` · [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch04/chapter4B_attention_transformer.ipynb)

**ไฟล์ที่เกี่ยวข้อง**

- [`ch4b_results.zip`](code/ch04/ch4b_results.zip)
- `ch4b_ckpt.zip`

#### บท 5A · Autoencoder

**เนื้อหาหลัก**

- Encoder–bottleneck–decoder
- เทียบกับ PCA
- denoising autoencoder
- latent space 2 มิติ
- จับความผิดปกติจาก reconstruction error และเลือก threshold จากชุด val

**Lab**

- `chapter5A_autoencoder.ipynb` · [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch05/chapter5A_autoencoder.ipynb)

**ไฟล์ที่เกี่ยวข้อง**

- [`ch5a_results.zip`](code/ch05/ch5a_results.zip)
- `ch5a_ckpt.zip`

#### บท 5B · VAE, GAN และ diffusion

**เนื้อหาหลัก**

- VAE (reparameterization, KL, β)
- interpolation ใน latent
- DCGAN และ mode collapse
- diffusion แบบย่อ (forward / reverse)
- วัดคุณภาพภาพที่สร้างด้วย classifier

**Lab**

- `chapter5B_generative.ipynb` · [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch05/chapter5B_generative.ipynb)

**ไฟล์ที่เกี่ยวข้อง**

- [`ch5b_results.zip`](code/ch05/ch5b_results.zip)
- `ch5b_ckpt.zip`
- ใช้ `ch5a_ckpt.zip` ได้ (ไม่บังคับ)

#### บท 6 · Reinforcement learning: Q-learning และ DQN

**เนื้อหาหลัก**

- Agent, environment, reward, return
- Q-learning แบบตาราง
- ε-greedy
- DQN, replay buffer, target network
- เทียบกับนโยบายสุ่ม ± SD

**Lab**

- `chapter6_rl.ipynb` · [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/kanokwatt/231342-Deep-Learning/blob/main/code/ch06/chapter6_rl.ipynb)

**ไฟล์ที่เกี่ยวข้อง**

- [`ch6_results.zip`](code/ch06/ch6_results.zip)
- `ch6_ckpt.zip`

## Notebook และชุดข้อมูลบทที่ 1

| Notebook | ชุดข้อมูล | เนื้อหา |
|:--|:--|:--|
| `chapter1_house_outlier.ipynb` | `house12.csv` | หาเส้นตรง ราคา = w × ขนาด + b ด้วยสูตรปิดของ Least Squares เทียบกรณีไม่รวมและรวม outlier (บ้านหลังที่ 12) · คำนวณ MSE และราคาทำนายที่ 200 ตร.ม. · ตรวจกับ `np.polyfit` |
| `chapter1_house600_forecast.ipynb` | `house600.csv` | ส่วนที่ 1: MLR เปรียบเทียบการปรับสเกลแบบ Z-score กับไม่ปรับสเกล (Gradient Descent) · ส่วนที่ 2: เปรียบเทียบ MLR, NN 1 ชั้นไม่มี ReLU, 2 ชั้นไม่มี ReLU, 1 ชั้น + ReLU, 2 ชั้น + ReLU ด้วย PyTorch (5 seed) และวัดชุด Test ครั้งเดียว |

| ไฟล์ CSV | แถว | คอลัมน์ | ใช้ใน |
|:--|--:|:--|:--|
| `house12.csv` | 12 | `size`, `rooms`, `income`, `lat`, `lon`, `price` | `chapter1_house_outlier.ipynb` (ใช้เฉพาะ `size` และ `price`) |
| `house600.csv` | 600 | `size`, `rooms`, `income`, `lat`, `lon`, `price` | `chapter1_house600_forecast.ipynb` (แบ่ง Train / Val / Test = 360 / 120 / 120 ตามลำดับแถว) |

หน่วย: `size` = ตร.ม. · `income` = รายได้เฉลี่ยของย่าน (พันบาท/เดือน) · `price` = ล้านบาท · ทั้งสองไฟล์เป็นข้อมูลสมมติสำหรับการสอน

ผลของ `chapter1_house600_forecast.ipynb` (เฉลี่ย 5 seed)

| โมเดล | พารามิเตอร์ | RMSE ฝึก | RMSE Val |
|:--|--:|--:|--:|
| MLR | 6 | 0.41 | 0.46 |
| NN 1 ชั้น ไม่มี ReLU | 225 | 0.42 | 0.46 |
| NN 2 ชั้น ไม่มี ReLU | 1,281 | 0.43 | 0.45 |
| NN 1 ชั้น + ReLU | 225 | 0.18 | 0.22 |
| NN 2 ชั้น + ReLU | 1,281 | 0.15 | 0.20 |

## Notebook บทที่ 2

| Notebook | ชุดข้อมูล | เนื้อหา |
|:--|:--|:--|
| `chapter2_part1_mnist_convnet.ipynb` | MNIST (โหลดผ่าน `keras.datasets`) | คำนวณ convolution ด้วยมือด้วย NumPy · สูตรขนาด output O = (N + 2P − K) / S + 1 · ConvNet ด้วย Functional API (104,202 parameter) · กราฟ accuracy และ loss · เทียบกับ Dense network (407,050 parameter) · ดู feature map ของชั้น Conv2D |
| `chapter2_part2_dogs_vs_cats.ipynb` | Kaggle Dogs vs Cats (2013) แบ่งย่อย train 1,000 / validation 500 / test 1,000 ภาพ | ดาวน์โหลดผ่าน Kaggle API · `image_dataset_from_directory` · ConvNet ฝึกจากศูนย์ · data augmentation + dropout · feature extraction ด้วย VGG16 · fine-tuning block5 · ตารางสรุปผล 4 โมเดล |

`chapter2_part2_dogs_vs_cats.ipynb` บันทึกโมเดล 4 ไฟล์: `convnet_from_scratch.keras` · `convnet_from_scratch_with_augmentation.keras` · `feature_extraction_with_data_augmentation.keras` · `fine_tuning.keras` ต้องมีบัญชี Kaggle กด Join Competition `dogs-vs-cats` และอัปโหลด `kaggle.json` ก่อนรัน แนะนำให้เปิด GPU บน Colab

## ผลหลักของแต่ละบท (รันจริง)

| บท | งาน | โมเดลเด่น | ตัววัด | ผล | ค่าเทียบ |
|:--|:--|:--|:--|--:|--:|
| 1 | บ้าน 600 หลัง (ชุด Val) | NN 2 ชั้น + ReLU | RMSE (ล้านบาท) | 0.20 | 0.46 |
| 2 | Dogs vs Cats | VGG16 fine-tuning | Accuracy (%) | 97.9 | 66.5 |
| 3A | Dogs vs Cats (ฝึกจากศูนย์) | mini-Xception | Accuracy (%) | 76.4 ± 2.4 | 66.5 |
| 3B | Oxford-IIIT Pet segmentation | U-Net แบบย่อ | Mean IoU (%) | 72.4 ± 0.6 | 19.2 |
| 4A | Jena พยากรณ์ 24 ชม. | LSTM(16) + เตรียมข้อมูลแบบ all | Test MAE (°C) | 2.345 ± 0.015 | 2.622 |
| 4B | Jena พยากรณ์ 24 ชม. | Transformer patch 12 + sin/cos PE | Test MAE (°C) | 2.486 ± 0.016 | 2.622 |
| 5A | ECG5000 จับความผิดปกติ | Autoencoder | ROC AUC | 0.997 ± 0.001 | 0.986 |
| 5B | Fashion-MNIST สร้างภาพ | DCGAN | ความมั่นใจของ classifier | 0.766 ± 0.006 | 0.890 |
| 6 | CartPole-v1 | DQN (เลือก checkpoint จาก val) | รางวัลเฉลี่ย | 500.0 ± 0.0 | 23.1 |

หมายเหตุ
- ค่าเทียบของบทที่ 1 คือ MLR · บทที่ 1 ใช้ 5 seed บทที่ 3A–6 ใช้ 3 seed (ค่าที่มี ± คือ SD)
- ค่าเทียบของบทที่ 2–3A คือ ConvNet เล็กที่ฝึกจากศูนย์ในบทที่ 2 · บทที่ 3B คือการทายพื้นหลังทั้งภาพ · บทที่ 4A–4B คือการทายว่าอุณหภูมิอีก 24 ชม. เท่ากับตอนนี้ · บทที่ 5A คือ PCA 8 มิติ · บทที่ 5B คือค่าของภาพจริงจากชุด test (เพดาน) · บทที่ 6 คือนโยบายสุ่ม
- Transformer ในบทที่ 4B ใช้ค่าตั้งต้นชุดเดียวที่ไม่ได้จูน ผลนี้ไม่ได้แสดงว่า Transformer แพ้ LSTM เสมอ
- ผลอาจต่างเล็กน้อยเมื่อรันซ้ำ เพราะการคำนวณบน GPU ไม่ deterministic

## วิธีใช้ notebook

1. เปิด notebook ใน Google Colab และตั้ง Runtime เป็น GPU
2. ตั้งค่า `MODE` ในเซลล์แรก
   - `MODE = "load"` โหลด checkpoint ที่ฝึกไว้แล้ว (อัปโหลดไฟล์ `chX_ckpt.zip` ไว้ข้าง notebook) เหมาะกับการเรียนในคาบ
   - `MODE = "train"` ฝึกใหม่ทั้งหมด
3. บาง notebook มี `RESUME = True` (ข้ามรอบที่ฝึกเสร็จแล้ว) และ `WORKDIR` (ตั้งให้บันทึกลง Google Drive ได้)
4. เมื่อรันเสร็จ notebook จะสร้าง `chX_results.zip` (ไฟล์ JSON ผลลัพธ์ กราฟ และ history)

## โครงสร้างโฟลเดอร์

```
.
├── README.md
├── Slide/
│   ├── pdf/      สไลด์ประกอบการสอน (PDF) บทที่ 1–6
│   ├── images/   ภาพสรุป (Cheat Sheet, Notes, Q-Learning)
│   └── ppt/      ต้นฉบับ PowerPoint (เก็บเฉพาะในเครื่อง ไม่ upload / อยู่ใน .gitignore)
└── code/
    ├── ch01/   chapter1_house_outlier.ipynb, chapter1_house600_forecast.ipynb, house12.csv, house600.csv
    │           (ไฟล์เก่า: house.csv, house.py, house_linear.py)
    ├── ch02/   chapter2_part1_mnist_convnet.ipynb, chapter2_part2_dogs_vs_cats.ipynb,
    │           *.keras (4 โมเดล), cats_vs_dogs_small.zip
    ├── ch03/   chapter3A_modern_convnets_v2.ipynb, chapter3B_segmentation.ipynb,
    │           results_ch3a.json, results_ch3b.json, wrong_predictions.json,
    │           ch3a_outputs.zip, ch3b_results.zip, ch3b_ckpt.zip
    ├── ch04/   chapter4A_timeseries_v3.ipynb, chapter4B_attention_transformer.ipynb,
    │           ch4a_*.zip, ch4b_*.zip (ไฟล์เก่า: chapter4A_timeseries.ipynb)
    ├── ch05/   chapter5A_autoencoder.ipynb, chapter5B_generative.ipynb, ch5a_*.zip, ch5b_*.zip
    └── ch06/   chapter6_rl.ipynb, ch6_*.zip
```

ไฟล์ `fine_tuning.keras` อยู่ใน `code/ch02/` และบทที่ 3A ต้องใช้ ให้คัดลอกไปวางคู่กับ notebook ของบทที่ 3A (หรืออัปโหลดขึ้น Colab ด้วยกัน)

Notebook บทที่ 1 อ่านไฟล์ CSV จากโฟลเดอร์เดียวกัน จึงควรวาง CSV ไว้คู่กับ notebook (บน Colab ให้อัปโหลด CSV ก่อนรัน)

อย่า commit `kaggle.json` ลง repository เพราะเป็น API token ส่วนตัว (เพิ่มชื่อไฟล์นี้ใน `.gitignore`)

ไฟล์ checkpoint (`*_ckpt.zip`) แนะนำให้แนบใน GitHub Releases แทนการ commit ลง repository

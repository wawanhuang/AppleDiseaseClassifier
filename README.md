# Apple Leaf Disease Classifier

A convolutional neural network (CNN) that sorts apple leaf images into four classes: **Apple Scab**, **Black Rot**, **Cedar Apple Rust** and **Healthy**.

**Result:** 84% accuracy on 196 held-out test images (first model).

Demo: [Hugging Face Space](https://huggingface.co/spaces/kurniawanew/ApplePlanDiseaseDetection) (it may need a restart after inactivity)

## Data

Source: [Plant Village dataset on Kaggle](https://www.kaggle.com/datasets/tushar5harma/plant-village-dataset-updated), apple images only.

| Split      | Images |
| ---------- | ------ |
| Training   | 1,047  |
| Validation | 696    |
| Test       | 196    |

The four classes are close to balanced. Images are resized to 150 x 150 pixels and pixel values are scaled to 0-1.

## Method

1. Explore class balance and color distribution.
2. Augment images with rotation, shifts, shear, zoom, flips and brightness changes.
3. Train two CNNs for 20 epochs each, using the Adam optimizer.
4. Score on the separate test folder.

|                           | Model 1     | Model 2          |
| ------------------------- | ----------- | ---------------- |
| Convolution filters       | 128, 64, 32 | 32, 64, 128      |
| Dropout                   | 0.5         | None             |
| Parameters                | 4.8 million | 19.0 million     |
| Final validation accuracy | 90.1%       | 92.0%            |
| Test accuracy             | 84%         | Not yet measured |

Model 2 is the version saved in the notebook as `sequential_model.keras`.

## Test results (Model 1)

| Class            | Precision | Recall | F1   | Images |
| ---------------- | --------- | ------ | ---- | ------ |
| Apple Scab       | 0.97      | 0.65   | 0.78 | 51     |
| Black Rot        | 0.78      | 1.00   | 0.88 | 50     |
| Cedar Apple Rust | 0.90      | 0.86   | 0.88 | 44     |
| Healthy          | 0.79      | 0.86   | 0.82 | 51     |

**Main weakness:** the model misses about one in three Apple Scab leaves (recall 0.65). In real use, those diseased plants would go untreated.

## Known issues

- **Model 2 has no valid test score yet.** The original notebook reused Model 1's predictions when evaluating Model 2. The code is fixed, and `evaluate.py` will produce the score.

## Limitations

- The test set is small, so the accuracy could shift noticeably with different images.
- The validation images were also augmented, so validation accuracy is not directly comparable with test accuracy.
- The model always picks one of the four classes, even for a photo that is not an apple leaf.
- It has not been tested on photos taken in orchards.

## Files

| File                         | Purpose                                      |
| ---------------------------- | -------------------------------------------- |
| `P2G7_wawan.ipynb`           | Exploration, training and evaluation         |
| `P2G7_wawan_inference.ipynb` | Prediction on a single image                 |
| `evaluate.py`                | Scores the saved model on the test images    |
| `deployment/`                | Streamlit app                                |
| `url.txt`                    | Links to the dataset, trained model and demo |

## Run it

```bash
git clone https://github.com/wawanhuang/AppleDiseaseClassifier.git
cd AppleDiseaseClassifier
pip install tensorflow opencv-python pillow numpy pandas matplotlib seaborn plotly scikit-learn notebook
jupyter notebook P2G7_wawan.ipynb
```

Download the images from the link in `url.txt` first, and place them in `Apple/Train/` and `Apple/Test/`.

To score the saved model without retraining, download it from the link in `url.txt`, then run:

```bash
python evaluate.py --model sequential_model.keras --test-dir Apple/Test
```

To start the app, put `sequential_model.keras` in `deployment/`, then run:

```bash
pip install -r deployment/requirements.txt
streamlit run deployment/app.py
```

## Credits

Individual assignment for the Hacktiv8 Data Science program, 2024. Evaluation and app code corrected in December 2026.

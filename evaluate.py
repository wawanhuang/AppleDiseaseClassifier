"""Score the saved model on the test images, without retraining.

Usage: python evaluate.py --model sequential_model.keras --test-dir Apple/Test
"""
import argparse

import numpy as np
import tensorflow as tf
from sklearn.metrics import classification_report, confusion_matrix

IMG_SIZE = 150


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--model", default="sequential_model.keras")
    parser.add_argument("--test-dir", default="Apple/Test")
    args = parser.parse_args()

    test = tf.keras.preprocessing.image.ImageDataGenerator(rescale=1.0 / 255).flow_from_directory(
        args.test_dir,
        target_size=(IMG_SIZE, IMG_SIZE),
        class_mode="sparse",
        batch_size=32,
        shuffle=False,
    )
    model = tf.keras.models.load_model(args.model)
    predicted = np.argmax(model.predict(test, verbose=0), axis=1)
    names = list(test.class_indices)

    print(classification_report(test.classes, predicted, labels=range(len(names)), target_names=names, zero_division=0))
    print("Confusion matrix (rows = actual, columns = predicted):")
    print(confusion_matrix(test.classes, predicted, labels=range(len(names))))


if __name__ == "__main__":
    main()

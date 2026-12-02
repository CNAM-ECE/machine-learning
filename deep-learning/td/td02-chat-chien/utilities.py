"""Chargement du jeu de données Chat vs Chien (images 64x64 en niveaux de gris).

Adapté de MachineLearnia/Deep-Learning-Youtube : les fichiers HDF5 sont lus
dans le dossier ``dataset/`` placé à côté de ce module.
"""

from pathlib import Path

import h5py
import numpy as np

DATA_DIR = Path(__file__).resolve().parent / "dataset"


def load_data():
    with h5py.File(DATA_DIR / "trainset.hdf5", "r") as train_dataset:
        X_train = np.array(train_dataset["X_train"][:])  # (m_train, 64, 64)
        y_train = np.array(train_dataset["Y_train"][:])  # (m_train, 1)

    with h5py.File(DATA_DIR / "testset.hdf5", "r") as test_dataset:
        X_test = np.array(test_dataset["X_test"][:])  # (m_test, 64, 64)
        y_test = np.array(test_dataset["Y_test"][:])  # (m_test, 1)

    return X_train, y_train, X_test, y_test

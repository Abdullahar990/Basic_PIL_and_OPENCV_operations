import json
import os
from pathlib import Path

import matplotlib
import pytest

matplotlib.use("Agg")
import cv2
import numpy as np

HERE = Path(__file__).parent


@pytest.fixture(scope="module")
def nb():
    """Runs the notebook's own code cells and returns its variables."""
    os.chdir(HERE)
    names = {}
    for cell in json.loads((HERE / "Basic_PIL_and_OPENCV_operations.ipynb").read_text())["cells"]:
        if cell["cell_type"] == "code":
            exec("".join(cell["source"]), names)
    return names


def test_gray_uses_rgb_weights(nb):
    rgb = cv2.imread("cat.jpeg", cv2.IMREAD_COLOR_RGB)
    assert np.array_equal(nb["gray_image"], cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY))


def test_first_channel_is_red(nb):
    rgb = cv2.imread("cat.jpeg", cv2.IMREAD_COLOR_RGB)
    assert rgb[:, :, 0].mean() > rgb[:, :, 2].mean()  # the cat is orange
    assert nb["cv_red"][-1, -1] == rgb[-1, -1, 0]

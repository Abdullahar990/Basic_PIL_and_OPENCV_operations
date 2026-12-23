# Basic Pillow and OpenCV operations

First steps with images: loading, grayscale, quantising, splitting channels, rotating, flipping, cropping and drawing.

**More:** https://m-abdullah-ab.vercel.app/notebooks

![Saved output of the notebook](output.png)

## Run it

```sh
pip install -r requirements.txt jupyter
jupyter notebook Basic_PIL_and_OPENCV_operations.ipynb
```

Tests: `pip install pytest ipykernel nbclient`, then `pytest`. They run the notebook's code cells and check the results.

## Input image

`cat.jpeg` is `skimage.data.chelsea()` from [scikit-image](https://scikit-image.org/), a photo of a cat by Stefan van der Walt, released as CC0. It replaces the original input, which was not in the repo.

## Limits

- The crop and rectangle coordinates are fixed numbers.
- Tried on this one image only.

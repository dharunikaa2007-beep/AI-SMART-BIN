# AI Smart Bin

A waste-sorting project with a synthetic image dataset generator for four categories: organic, paper, plastic, and metal. The generated images are intended for classification experiments in the smart bin project.

## Generate the dataset

The script creates 500 images per category, for 2,000 images total. Each image is 224 × 224 pixels and is saved under `dataset/`.

Install the required packages:

```bash
python -m pip install pillow tqdm
```

Run the generator:

```bash
python generate_dataset.py
```

## Categories

- Organic
- Paper
- Plastic
- Metal

## Note

These images are simple synthetic shapes, not photographs of real waste. The README describes the dataset generator; add the camera and classification steps once that code is included.

# vertical-slit-synth

Extracts and stretches the center vertical column of an image into a new canvas, creating a unique color-bar visualization.

## What it does
1. Generates a synthetic test image featuring rich horizontal gradients and geometric overlays.
2. Isolates the exact 1-pixel-wide vertical column running down the center of the image.
3. Horizontally stretches that single slice across a new output frame using nearest-neighbor interpolation to preserve vibrant color blocks.
4. Saves both the source image (`input_image.png`) and the resulting visualization (`column_slice_output.png`) to disk without requiring any GUI or display.

## How to run

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Run the script:
   ```bash
   python main.py
   ```
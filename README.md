# LandAreaCalculator
# Land Area Calculator

A small Python project that estimates the real-world area of a piece of land from a map image.

## How it works

1. OpenCV reads the map image and detects the land boundaries.
2. You click two reference points on the map and enter the real distance between them. This sets the scale.
3. You click the boundary you want to measure, and the program converts its pixel area into a real area using that scale.
4. The result is shown in the unit you choose.

## Tech used

Python, OpenCV, NumPy

## How to run

```bash
git clone https://github.com/NKSMDR/LandAreaCalculator.git
cd LandAreaCalculator
pip install opencv-python numpy
python image.py
```

Put your map image in the project folder and name it `img.png`. Press `q` to close the program.

## Notes and limitations

- This is a small learning project that works with local map images.
- You have to pick the two reference points yourself, so the result is only as good as your scale.
- It works best on maps with clearly visible boundaries. The area is an estimate, and its accuracy depends on the image quality.

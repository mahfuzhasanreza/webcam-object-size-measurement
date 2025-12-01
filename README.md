# Object Measurement with Webcam

This project provides Python tools to **measure real-world object sizes** using a webcam. It includes two scripts:

1. **Manual measurement between two points**
2. **Automatic object detection and size calculation**

---

## Setup
To get started, follow these steps:

### 1. Cloning the Repository
To clone this repository, use the following command:

```bash
git clone https://github.com/mahfuzhasanreza/webcam-object-size-measurement.git
cd webcam-object-size-measurement
```

### 2. Setting Up the Environment
Create and activate a **virtual environment** (optional but recommended):

* On Windows:

```bash
python -m venv venv
venv\Scripts\activate
```
* On macOS/Linux:
```bash
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
You need to install the required Python packages.

**Requirements**:
* Python 3.x
* OpenCV (`opencv-python`)
* NumPy (`numpy`)

Install all dependencies at once using:

```bash
pip install -r requirements.txt
```

---

## Files

### 1. `measure-two-point-size.py`
- Allows the user to **click two points** on the webcam feed.  
- Calculates the **distance in cm** using a pre-defined pixel-to-cm ratio.  
- Useful for **manual measurements** or calibration.

**Usage:**
1. Run the script:
   ```bash
   python measure-two-point-size.py
   ```

2. Click **two points** on the object in the webcam feed.

3. The distance between points will be displayed in **cm**.

---

### 2. `object-size-detector.py`

* Automatically detects objects in the webcam feed.
* Draws a **bounding rectangle** around each object.
* Calculates **width and height in cm** using a pixel-to-cm ratio from a reference object.
* Works best if objects are **at the same distance from the camera** as the reference object.

**Usage:**
1. Place a reference object of known width in the frame.

2. Run the script:
   ```bash
   python object-size-detector.py
   ```

3. Bounding boxes and size labels will appear automatically.

---

## Sample Output
The following images demonstrate the output of both scripts:

### Manual Measurement
![Manual Measurement](/test-result/two-point-size-measure.png)

### Automatic Object Detection
![Automatic Detection](/test-result/object-size-measure.png)

---

## Notes

* The **pixel-to-cm ratio** must be calibrated using a reference object at the same distance as the target object.
* Objects must **contrast with the background** for automatic detection.
* ESC key exits the webcam feed.
* Using a **virtual environment** is recommended to avoid dependency conflicts with other Python projects.

---

## Future Improvements

* Automatic detection of the reference object without manual ratio setup.

---

<br>

## _Author: [Mahfuz Hasan Reza](https://github.com/mahfuzhasanreza/)_
### _Get Connected with [Learn With Mahfuz](https://www.youtube.com/@learn-with-mahfuz)_
  - _Subscribe to my channel on [YouTube](https://www.youtube.com/@learn-with-mahfuz)_
  - _Follow me on [LinkedIn](https://www.linkedin.com/company/learn-with-mahfuz)_
  - _Follow me on [Facebook](https://www.facebook.com/learnwithmahfuzofficial)_
  - _Connect with me on [LinkedIn](https://www.linkedin.com/in/mahfuzhasanreza/)_
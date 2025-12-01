# Object Measurement with Webcam

### `measure-two-point-size.py`
- Allows the user to **click two points** on the webcam feed.  
- Calculates the **distance in cm** using a pre-defined pixel-to-cm ratio.  
- Useful for **manual measurements** or calibration.

**Usage:**
1. Create and activate a **virtual environment** (optional but recommended):

   - On Windows:
     ```bash
     python -m venv venv
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     python -m venv venv
     source venv/bin/activate
     ```

2. Install dependencies:  
   ```bash
   pip install -r requirements.txt
    ```

3. Run the script:

   ```bash
   python measure-two-point-size.py
   ```

4. Click **two points** on the object in the webcam feed.

5. The distance between points will be displayed in **cm**.
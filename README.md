# 💵 Saudi Currency Detection Application

A real-world Computer Vision application designed to detect and classify Saudi Arabian Banknotes (5, 50, 100, 500 SAR) and instantly announce the detected denomination via Arabic Text-to-Speech (TTS). 

This project aims to assist visually impaired individuals and streamline cash verification using deep learning techniques.

---

## 🎥 Demonstration Video

![Application Demo](demo.gif)

---

## 💡 Problem & Solution

* **Problem:** Visually impaired individuals face challenges recognizing different Saudi currency paper notes quickly and independently.
* **Solution:** An end-to-end interactive Computer Vision application built with **YOLOv8** and **Streamlit**. It processes images, identifies banknote classes, applies non-repetitive filtering, and speaks out the denomination in Arabic (`ar-SA`).

---

## 🛠️ Tech Stack & Technologies

* **Framework & Model:** YOLOv8 (Ultralytics) for Object Detection
* **User Interface:** Streamlit Framework
* **Data Preparation & Labeling:** Roboflow (Dataset balance and augmentation)
* **Audio Engine:** Web Speech API (Browser-native Arabic TTS via JavaScript)
* **Programming Language:** Python 3.9+

---

## SDAIA - Computer Vision Program

* **https://github.com/wteen-alghamdy/saudi-currency-app.git

---

## 📂 Project Structure

```text
├── app.py          # Main Streamlit web application & prediction logic
├── best.pt         # Fine-tuned YOLOv8 model weights
├── demo.gif        # Demo recording showcasing app functionality
└── README.md       # Technical project documentation

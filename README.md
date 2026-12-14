# Food Image Classification Using Convolutional Neural Networks and Transfer Learning

## Project Overview

Food is an important part of everyday life, and identifying different food categories from images is an interesting application of Artificial Intelligence.

This project focuses on developing a Food Image Classification System using Deep Learning. We explored how neural networks can learn visual features from food images and use them to identify different food categories.

The project applies Convolutional Neural Networks (CNNs) and Transfer Learning to build and evaluate image classification models.

## Project Team

- Nabakka Mary
- Winnie Among

## Objectives

The main objectives of this project were to:

- Explore and prepare a food image dataset for classification.
- Understand the use of deep learning in image recognition.
- Develop and train different neural network models.
- Apply transfer learning using MobileNetV2.
- Evaluate and compare the performance of the trained models.
- Develop an application that allows users to upload food images and receive predictions.

## Dataset

We used the **Food-101 dataset**, obtained from Hugging Face.

The dataset contains:

- 101 different food categories.
- 101,000 food images.
- 1,000 images for each food category.

Dataset source: [Food-101 on Hugging Face](https://huggingface.co/datasets/ethz/food101)

## Data Preparation

The dataset was prepared for model training and evaluation through the following steps:

- Loading the food images and their corresponding labels.
- Resizing images to 64 × 64 pixels.
- Converting images into RGB format.
- Normalizing pixel values to a range of 0 to 1.
- Dividing the data into training, validation and testing sets.

The dataset was divided into:

| Dataset | Number of images |
|---|---:|
| Training | 60,600 |
| Validation | 15,150 |
| Testing | 25,250 |

## Models Developed

We explored three deep learning approaches:

### 1. Dense Neural Network

A Dense Neural Network was developed as an initial approach to image classification. It was trained for 3 epochs to establish a baseline for our experiments.

### 2. Convolutional Neural Network (CNN)

A CNN model was developed to learn visual patterns and features from food images. It was trained for 5 epochs and evaluated using the test dataset.

### 3. MobileNetV2 – Transfer Learning

We used MobileNetV2, a pre-trained deep learning model, through transfer learning. This approach allowed us to use previously learned image features for our food classification task. The model was trained for 3 epochs.

## Model Performance

The CNN and MobileNetV2 models were evaluated using the same test dataset.

| Model | Training epochs | Test accuracy |
|---|---:|---:|
| CNN | 5 | 16.44% |
| MobileNetV2 | 3 | 26.12% |

MobileNetV2 achieved the higher test accuracy of 26.12% and was selected as our best-performing model.

## Model Evaluation

We used several evaluation techniques to understand model performance:

- Accuracy and loss.
- Precision, recall and F1-score.
- Classification report.
- Confusion matrix.
- Examination of incorrectly classified images.

These techniques helped us understand how the models performed across the different food categories.

## Application

The project includes a web-based Food Image Classification application. Users can upload a food photograph and receive the model's predicted food categories.

**Hosted application:**  
[Food Image Classifier on Hugging Face](https://huggingface.co/spaces/NabakkaMary/food-image-classifier)

## Trained Model

The trained MobileNetV2 model and its corresponding class names are hosted on Hugging Face.

[View our Food Image Classification Model](https://huggingface.co/NabakkaMary/food-image-classification-model)

## Application Testing

During application testing, a pizza image was uploaded to the deployed food classification system. The MobileNetV2 model correctly predicted the food category as pizza with a confidence score of 99.69%. This demonstrated that the hosted application could receive an image, process it and return a prediction.

## Technologies Used

- Python
- TensorFlow and Keras
- NumPy
- Pandas
- Matplotlib
- Scikit-learn
- Google Colab
- Hugging Face
- Gradio
- GitHub

## Responsible Use

Food image classification can support learning and research in computer vision. The predictions produced by the system should be understood as model-based estimates. Dataset representation and image quality are important considerations when interpreting classification results.

## Conclusion

Through this project, we gained practical experience in preparing image datasets, building deep learning models, applying transfer learning and evaluating classification performance.

Comparing the different approaches helped us understand the value of convolutional neural networks and pre-trained models in image classification.

The project also gave us an opportunity to apply data science concepts to a practical real-world problem.

---

**Project by Nabakka Mary and Winnie Among**  
*Applied Data Science Capstone Project – 2026*

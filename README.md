# Food Image Classification System Using CNNs and Transfer Learning

## 1. Problem Definition

Many people cannot tell what a dish is just by looking at it. This affects three groups in particular:

- **People managing their diet**, such as people with diabetes or people counting calories, who need the name of a dish before they can look up its nutrition.
- **People with food allergies or restrictions**, who want to know what a dish is before eating it.
- **Travellers, students and people trying new cuisines**, who meet unfamiliar dishes and cannot name or search for them.

Typing a description into a search engine is difficult when you do not know the dish's name. Our system lets a user upload a photo of a dish and returns the most likely food category with a confidence score. The user can then use that name to look up ingredients, nutrition information or recipes.

**Application area:** Computer Vision (image classification).

### Data Cleaning

- All images were converted to RGB so that grayscale or other formats do not break the models.
- [Corrupt or unreadable images were checked for and removed: X images removed.]  <-- keep this line only if you really did it
- The validation set was taken from the official training images using a [stratified / random] split with random seed [42], so every food category is represented in each set. The official Food-101 test images were used as our test set and were never used for training.
- 
## 2. Project Objectives

The main objectives of this project are to:

- Develop a deep learning model for food image classification.
- Explore and prepare the Food-101 dataset.
- Train and compare different neural network architectures.
- Evaluate model performance using appropriate classification metrics.
- Deploy the selected model through a user-friendly web application.
- Demonstrate how deep learning can be applied to image recognition.

## 3. Dataset Description

The project uses the **Food-101 dataset**, obtained from Hugging Face.

**Dataset:** [Food-101 on Hugging Face](https://huggingface.co/datasets/ethz/food101)

The dataset contains:

- 101 food categories.
- 101,000 food images.
- 750 training images per category.
- 250 test images per category.

Dataset Licensing and Usage

The Food-101 dataset is obtained from Hugging Face. Its licence metadata is listed as unknown. According to the dataset documentation, the images originate from Foodspotting and are not owned by ETH Zurich. Any use beyond scientific fair use requires permission from the respective image owners in accordance with Foodspotting's terms of use.

The dataset was used for academic learning and research purposes.

Dataset source: https://huggingface.co/datasets/ethz/food101

### Data Preparation

The images were prepared before model training through the following steps:

1. Loading the Food-101 dataset.
2. Resizing images to 64 × 64 pixels.
3. Converting images to RGB format.
4. Normalizing pixel values to a range of 0 to 1.
5. Organizing the data into training, validation and testing sets.

### Dataset Splitting

The dataset was organized as follows:

| Dataset | Number of Images |
|---|---:|
| Training | 60,600 |
| Validation | 15,150 |
| Testing | 25,250 |
| **Total** | **101,000** |


## 4. Exploratory Data Analysis

Exploratory Data Analysis (EDA) was performed to understand the dataset before training the models.

**Finding 1: Class distribution.** All 101 food categories have the same number of images (750 training and 250 test per category), so the dataset is balanced and accuracy is a fair metric.

**Finding 2: Image sizes and shapes.**  The original images have different widths, heights and aspect ratios, with most having a longest side of about 512 pixels. Because of this, all images were resized to 64 × 64 pixels, which also reduces detail.

![Image sizes](results/eda_image_sizes.png)

**Finding 3: Variety within the images.** [Write what you saw in the sample images, for example: photos have very different lighting, backgrounds and angles, some contain several foods in one image, and some categories look very similar (for example cup cakes and chocolate cake).]

![Sample images](results/eda_samples.png)
These steps helped us understand the data and prepare it for model development.

## 5. Models Developed

Three neural network approaches were explored during the project.

### A. Dense Neural Network

A Dense Neural Network was developed as an initial experiment to explore image classification using neural network layers.

### B. Convolutional Neural Network (CNN)

A CNN was developed as a baseline image classification model. It uses convolutional and pooling layers to learn visual features from food images.

### C. MobileNetV2 (Transfer Learning)

MobileNetV2 was implemented using transfer learning. It uses a pre-trained architecture to extract useful image features and adapt them to the food classification task.

MobileNetV2 was selected as the final model because it achieved better test accuracy than the CNN baseline.

## 6. Model Performance and Comparison

The models were evaluated using the test dataset.

| Model | Training Epochs | Test Accuracy |
|---|---:|---:|
| CNN Baseline | 5 | 16.44% |
| MobileNetV2 | 3 | 26.12% |

### Selected Model

MobileNetV2 achieved a test accuracy of **26.12%**, compared with 16.44% for the CNN baseline.

This represents an improvement of 9.68 percentage points in test accuracy.

MobileNetV2 was therefore selected for deployment.

Additional evaluation was performed using precision, recall, F1-score, a confusion matrix and examples of incorrect predictions.

The confusion matrix analysis used a sample of 2,000 test images.

## 7. Model Evaluation

The selected model was examined using several evaluation techniques:

- **Accuracy:** Measures the proportion of correctly classified images.
- **Precision:** Measures how many images predicted as a particular category were correct.
- **Recall:** Measures how many actual images in a category were correctly identified.
- **F1-score:** Combines precision and recall.
- **Confusion Matrix:** Shows correct and incorrect classifications across food categories.
- **Incorrect Prediction Analysis:** Helps identify examples where the model makes mistakes.

These evaluation methods provided a broader understanding of the model's performance.

## 8. Model Hosting

The trained MobileNetV2 model and its class names were uploaded to Hugging Face.

**Hugging Face Model Repository:**

[Food Image Classification Model](https://huggingface.co/NabakkaMary/food-image-classification-model)

The repository contains:

- `food_classification_model.keras` – The trained classification model.
- `class_names.json` – The food category labels used by the model.

The web application downloads these files from Hugging Face when loading the model.

## 9. Web Application
### Application Features

Users can:

1. Upload food images in JPG, JPEG or PNG format.
2. Preview the uploaded image.
3. Submit the image for classification.
4. View the top three predicted food categories with confidence scores.
5. See a clear error message if the uploaded file is not a valid image. [keep only if your app does this]
6. Use the application on both a phone and a computer.

### Application Testing

The deployed application was tested with sample food images. These are demonstrations, not a measure of overall accuracy (see Section 6 for the full test results).

| Test image | Predicted category | Confidence |
|---|---|---:|
| Pizza | Pizza | 99.69% |
| Grilled chicken, rice and salad | Lobster roll sandwich (incorrect) | 26.41% |

The pizza image was correctly identified. The second image contained several foods and was misclassified, which shows that the model struggles with mixed plates and that low confidence scores often indicate an unreliable prediction.

The model is deployed through a web application built using Streamlit.

**Live Application:**

[Open the Food Image Classification System](https://applied-data-science-nabakka-mary-and-winnie-among-mh3bh9afj8c.streamlit.app/)

### Application Features

Users can:

1. Upload food images in JPG, JPEG or PNG format.
2. Preview the uploaded image.
3. Submit the image for classification.
4. View the top three predicted food categories.
5. View the confidence scores for each prediction.

### Application Testing

The deployed application was tested using sample food images.

One of the tests involved uploading a pizza image.

The model returned the following results:

| Predicted Category | Confidence |
|---|---:|
| Pizza | 99.69% |
| Paella | 0.05% |
| Macaroni and Cheese | 0.04% |

The model correctly identified the pizza image, demonstrating that the deployed application could process an uploaded image and return classification results.

Another test using an image containing grilled chicken, rice and salad returned `lobster_roll_sandwich` as its highest prediction, with 26.41% confidence. This illustrates that predictions can vary depending on the image.

## 10. Technologies and Tools Used

The project was developed using the following technologies:

- Python – Main programming language.
- TensorFlow and Keras – Deep learning model development.
- MobileNetV2 – Transfer learning architecture.
- NumPy – Numerical operations.
- Matplotlib – Data visualization.
- Scikit-learn – Model evaluation.
- Google Colab – Model development and training.
- Hugging Face – Dataset access and trained model hosting.
- Streamlit – Web application development and deployment.
- GitHub – Project version control and collaboration.

## 11. How to Run the Application Locally

To run the application on a local computer:

### Step 1: Clone the Repository

```bash
git clone https://github.com/mugagga-dotcom/Applied-Data-Science-Nabakka-Mary-and-Winnie-Among.git
```

### Step 2: Open the Project Folder

```bash
cd Applied-Data-Science-Nabakka-Mary-and-Winnie-Among
```

### Step 3: Install the Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Run the Application

```bash
streamlit run streamlit_app.py
```

The application will open in a browser where users can upload food images and view predictions.


## 12. Responsible Use and Limitations

This system is intended for educational and experimental purposes only.

### Who could be harmed if the model makes mistakes

- **People with food allergies or medical diets** could eat something unsafe if they trust a wrong prediction.
- **People managing their weight or blood sugar**, such as people with diabetes, could look up the wrong nutrition information for a dish that was misidentified.
- **Users generally** may be misled by confident-looking scores. With a test accuracy of 26.12%, wrong predictions are common.

For these reasons, the application must **never** be used to decide whether a food is safe to eat or to make medical or dietary decisions.

### Bias in the data

- **Limited food diversity:** Food-101 contains mainly Western and Asian dishes. Many African and local foods (for example matooke, posho or rolex) are not included, so the model cannot recognise them and will wrongly name the closest known dish.
- **Image source bias:** The images come from one food-sharing website (Foodspotting) and often show restaurant-style presentation and good-quality cameras. Home-cooked meals, different plates, poor lighting or low-quality phone cameras may give worse results.
- **Label noise:** Some images in the dataset may be wrongly labelled.
- **Closed set:** The model can only choose from its 101 known categories. It will always give a food name, even for an image that is not food.

### Other limitations

- The model may incorrectly classify certain food images, especially visually similar foods.
- Image quality, lighting, background and presentation influence predictions.
- Images were resized to 64 × 64 pixels, which removes fine detail.
- The models were trained for a small number of epochs because of the limits of the free Colab GPU.
- Confidence scores should not be interpreted as guaranteed correctness.
- The app is hosted on the free Streamlit tier, so it may take time to wake up after a period of inactivity.

### Possible Improvements

- Train for more epochs and tune hyperparameters.
- Use a higher image resolution (for example 128 × 128 or 224 × 224).
- Explore other transfer learning models (such as EfficientNet) and fine-tune more layers.
- Add local and African dishes by collecting our own photos.
- Add a "not food" or "unknown" option for unclear images.
- Detect several foods in one image instead of choosing a single category.
- Evaluate on more real-world photos taken with phones.
### Possible Improvements

Future improvements could include:

- Training with more epochs and experimenting with model parameters.
- Increasing image resolution.
- Exploring additional transfer learning architectures.
- Improving classification performance across all food categories.
- Expanding testing using different real-world food images.

## 13. Conclusion

This project demonstrated the application of deep learning techniques in food image classification.

Different neural network approaches were explored, and MobileNetV2 achieved better test accuracy than the CNN baseline.

The selected model was successfully uploaded to Hugging Face and integrated into a Streamlit web application. The deployed system accepts food images and returns predicted categories with confidence scores.

The project provided practical experience in data preparation, exploratory data analysis, deep learning, model evaluation, deployment and collaborative software development.

## 14. Team Members and Contributions

**Nabakka Mary**
- Dataset preparation and preprocessing.
- Development and training of DNN, CNN and MobileNetV2 models.
- Model evaluation and performance comparison.
- Uploading the trained model to Hugging Face.
- Developing and deploying the Streamlit application.

**Winnie Among**
- Exploratory Data Analysis (EDA).
- Project documentation and README preparation.
- Analysis and presentation of project results.
- Testing the classification system.
- Preparing the project presentation and demonstration.


## 15. Project Links

| Resource | Link |
|---|---|
| GitHub Repository | [View Source Code](https://github.com/mugagga-dotcom/Applied-Data-Science-Nabakka-Mary-and-Winnie-Among) |
| Hugging Face Model | [View Trained Model](https://huggingface.co/NabakkaMary/food-image-classification-model) |
| Live Web Application | [Launch Application](https://applied-data-science-nabakka-mary-and-winnie-among-mh3bh9afj8c.streamlit.app/) |
| Dataset | [Food-101 Dataset](https://huggingface.co/datasets/ethz/food101) |

## 16. Sources and Acknowledgements

- **Dataset:** Bossard, L., Guillaumin, M. and Van Gool, L. (2014). *Food-101 – Mining Discriminative Components with Random Forests.* European Conference on Computer Vision (ECCV). Accessed through Hugging Face: https://huggingface.co/datasets/ethz/food101
- **Model architecture:** Sandler, M., Howard, A., Zhu, M., Zhmoginov, A. and Chen, L.-C. (2018). *MobileNetV2: Inverted Residuals and Linear Bottlenecks.* CVPR. Pretrained ImageNet weights were loaded through Keras Applications.
- **Libraries:** TensorFlow/Keras, NumPy, Matplotlib, scikit-learn, Hugging Face Hub and Streamlit.



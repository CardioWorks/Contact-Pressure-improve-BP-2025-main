Welcome to the "Optimizing Contact Pressure in Photoplethysmography to Improve Blood Pressure Biomedical Sensing" research. Its source code comprises three parts:

T1_Gaussian_decomposition_morphological_features_exaction:
It includes PPG Gaussian decompositon and 29 morpholigical features extracted from PPG and its derivatives. "main.m" calls the functions in the "functions" folder. It operates on MathsWorks MATLAB R2020b.

T2_Statistical_BP_features_extraction:
It includes the source code for 7 statistical, 9 blood pressure-related and 7 other features extraction from PPG. The original code can extract 464 features, only a portion of them were selected for the study. "main.py" is the main program.

It was adapted from Cisnal A, et al.'s research: Cisnal A, Fuchs B and Paez-Granados D. "VitalPy: A vital signal analysis package," 07, 2023. [Online]. doi: 10.1109/JBHI.2024.3411693, https://github.com/SCAI-Lab/VitalPy

T3_CNN_BiLSTM_BP_estimation:
It includes blood pressure estimation using CWT of PPG segments based on CNN-BiLSTM networks. 
"data_process.py" PPG preprocessing and CWT transform
"dataset_divide.py" divide CWT plots into training, validing and testing set
"train.py" calls the "CNN_LSTM.py" and "a_CNN_LSTM_2D_Bi.py" in the model folder
"predict.py" is used to estimate blood pressure. It operates on Python 3.7.


Authors: Ziyi Wang, Yongbo Liang and Mohamed Elgendi
First posted date: Oct 1, 2025
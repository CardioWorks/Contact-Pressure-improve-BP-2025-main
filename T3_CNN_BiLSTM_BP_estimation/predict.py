# Created on February 26, 2023
import os
import math
import time
import torch
import random
import numpy as np
from PIL import Image
from sklearn import metrics
from torchvision import transforms
from model.CNN_LSTM import CNN_LSTM
from model.a_CNN_LSTM_2D_Bi import a_CNN_LSTM_bi


# Parameters need to be changed：

# model_high.load_state_dict(torch.load('./result/80mmHg_high_model.pth', map_location='cpu'))
# model_low.load_state_dict(torch.load('./result/80mmHg_low_model.pth', map_location='cpu'))
    
# path = './target_data/test/cwt_80mmHg/'  folder of testset


def mape(y_true, y_pred):
    return np.mean(np.abs((y_pred - y_true) / y_true)) * 100


def smape(y_true, y_pred):
    return 2.0 * np.mean(np.abs(y_pred - y_true) / (np.abs(y_pred) + np.abs(y_true))) * 100


def predict(dir):
    device = torch.device(torch.device("cuda:0" if torch.cuda.is_available() else "cpu"))
    data_transform = {"data": transforms.Compose([transforms.ToTensor(),  
                                                  transforms.Resize((350, 230)),
                                                  transforms.Normalize(mean=(0.5, 0.5, 0.5), std=(0.5, 0.5, 0.5))])}

    
    img = Image.open(dir)
    img1 = img.convert('RGB')  

    img_p = data_transform["data"](img1)
    img_normalize = torch.unsqueeze(img_p, 0)
    model_high = a_CNN_LSTM_bi(input_size=15, hidden_size=15, num_layers=3)
    model_low = a_CNN_LSTM_bi(input_size=15, hidden_size=15, num_layers=3)
    model_high.load_state_dict(torch.load('./result0/30mmHg_high_model.pth',
                                          map_location=torch.device("cuda:0" if torch.cuda.is_available() else "cpu")))
    model_low.load_state_dict(torch.load('./result0/30mmHg_low_model.pth',
                                         map_location=torch.device("cuda:0" if torch.cuda.is_available() else "cpu")))
    with torch.no_grad():
        
        model_high = model_high.to(device)
        model_high.eval()
        model_low = model_low.to(device)
        model_low.eval()
        
        x = img_normalize.to(device)
        pred_low = model_low(x)
        pred_high = model_high(x)
        low_pred = pred_low.cpu().numpy()
        high_pred = pred_high.cpu().numpy()


    
    low_pred = math.ceil(low_pred)
    high_pred = math.ceil(high_pred)
    
    return low_pred, high_pred

if __name__ == '__main__':
    time_start = time.time()  
    path = './target_data0/test/cwt_30mmHg/'  # folder of testset
    print("current testing", path)

    low_pred = []
    high_pred = []
    low_true = []
    high_true = []

    image_paths = sorted(list(os.listdir(path)))  # Read all image names in the folder, write them to a list, and sort them.
    
    random.seed(0)
    random.shuffle(image_paths)
    for each_path in image_paths:
        file_path = os.path.join(path, each_path)
        
        low, high = predict(file_path)
        low_pred.append(low)
        high_pred.append(high)

        # Read labels
        low_ture = each_path.split('_')[0]  # diastolic blood pressure label
        
        low_ture1 = int(low_ture.split('.')[0])
        low_true.append(low_ture1)

        high_ture = each_path.split('_')[-1]  # systolic blood pressure label
        high_ture1 = int(high_ture.split('.')[0])
        high_true.append(high_ture1)

    time_end = time.time()  # program stop time
    time_sum = time_end - time_start  # running time of the program
    print('Running time：', time_sum)

print('length_low_pred', len(low_pred))
print('length_high_pred', len(high_pred))
print('length_low_true', len(low_true))
print('length_high_true', len(high_true))

print(path.split('/')[-2])

y_lowpred = np.array(low_pred)
y_highpred = np.array(high_pred)

y_lowtrue = np.array(low_true)
y_hightrue = np.array(high_true)

print('y_lowpred:',y_lowpred)
print('y_lowtrue:',y_lowtrue)
print('y_highpred:',y_highpred)
print('y_hightrue:',y_hightrue)

print('ME:')
print('{:.2f}'.format(np.mean(y_lowpred - y_lowtrue)))
print('{:.2f}'.format(np.mean(y_highpred - y_hightrue)))

print('SDE:')
print('{:.2f}'.format(np.std(y_lowpred - y_lowtrue)))
print('{:.2f}'.format(np.std(y_highpred - y_hightrue)))

print('MAE:')
print('{:.2f}'.format(metrics.mean_absolute_error(y_lowtrue, y_lowpred)))
print('{:.2f}'.format(metrics.mean_absolute_error(y_hightrue, y_highpred)))
print('MAPE:')
print('{:.2f}'.format(mape(y_lowtrue, y_lowpred)))
print('{:.2f}'.format(mape(y_hightrue, y_highpred)))

print('RMSE:')
print('{:.2f}'.format(np.sqrt(metrics.mean_squared_error(y_lowtrue, y_lowpred))))
print('{:.2f}'.format(np.sqrt(metrics.mean_squared_error(y_hightrue, y_highpred))))

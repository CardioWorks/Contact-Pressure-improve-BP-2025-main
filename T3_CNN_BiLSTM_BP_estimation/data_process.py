# coding:UTF-8
# Created on February 26, 2023

# 5s segmentation filtering-normalization-continuous wavelet transform
import pywt
import os.path
import numpy as np
import scipy.io as scio
import matplotlib.pyplot as plt
from sklearn import metrics
from sklearn import preprocessing
from torchvision import transforms


# Parameters need to be changed:
# path = './data/'      folder path of the input

# rootdir = './data'  folder path of the read data
# class_light = 'wave_40mm_2'  choose the infrared light of PPG
# dir_data = './src_data/cwt_40mmHg'  folder path of the saved data



# READ .mat file
def read_mat(filename, var_name):
    ppg_data = scio.loadmat(filename)
    ppg_30mm1 = ppg_data[var_name]  

    ppg_30mm4 = ppg_30mm1.flatten()  

    return ppg_30mm4



def TimeFrequencyCWT_2(t, data, savejpg_names, sampling_rate=400, totalscal=500, wavelet='cgau1'):
    fc = pywt.central_frequency(wavelet)  # central frequency
    cparam = 2 * fc * totalscal           # Calculate the wavelet scale corresponding to the frequency
    scales = cparam / np.arange(totalscal, 1, -1)
    [cwtmatr, frequencies] = pywt.cwt(data, scales, wavelet, 1 / sampling_rate)  # Continuous wavelet transform


    lim = np.linspace(0, 225, 60)                     # Determine the range of contour drawing
    
    plt.contourf(t, frequencies, abs(cwtmatr), lim)   # Drawing the contour
    plt.tight_layout()  
    plt.subplots_adjust(hspace=0.4)  
    plt.xticks([])  
    plt.yticks([])
    plt.axis('off')  
    fig.savefig(savejpg_names, bbox_inches='tight')
    
    plt.clf()  



# Print the file number
path = './OUTPUT/'         
files = os.listdir(path)   
num_png = len(files)       
print("Number of mat files:", num_png)

i = -1

# Labels
ls_low = [64, 53, 76, 70, 68, 55, 64, 67, 66, 63, 66, 67, 57, 55, 67, 56, 64, 58, 
          69, 64, 55, 75, 65, 65, 47, 67, 65, 57, 70, 54, 54, 62, 73, 66, 77, 83, 
          70, 64, 54, 66, 62, 74, 66, 62, 71, 53, 61, 67, 86, 62, 71, 55, 63, 57, 
          70, 64, 64, 77, 60, 67, 60, 68, 55, 66, 62, 70, 71, 68, 65, 60, 58, 72, 
          58, 81, 61, 89, 64, 100, 60, 70, 68, 61, 56, 69, 80, 64, 85, 71, 85, 77, 
          73, 71, 65, 77, 74, 75, 76, 88, 72, 66, 95, 92, 86, 77, 80, 79, 76, 74, 82, 
          74, 69, 68, 85, 84, 101, 79, 75, 72, 66, 78, 79, 91, 110, 80, 83, 97, 79, 96, 
          72, 80, 58, 69, 77, 63, 76, 116, 85, 79, 77, 72]

ls_high = [114, 94, 138, 107, 118, 112, 108, 117, 109, 101, 106, 113, 94, 85, 112, 110, 117, 99, 107, 95, 
           105, 113, 105, 109, 105, 105, 115, 97, 125, 92, 103, 110, 132, 105, 112, 135, 122, 142, 
           91, 112, 113, 109, 125, 110, 114, 96, 101, 107, 141, 99, 116, 93, 110, 102, 107, 105, 
           97, 119, 100, 108, 103, 110, 100, 124, 106, 125, 108, 115, 108, 101, 95, 124, 94, 148, 
           98, 128, 103, 155, 114, 132, 116, 96, 101, 118, 142, 132, 145, 113, 122, 128, 109, 111, 
           110, 124, 151, 155, 118, 147, 129, 106, 153, 176, 141, 122, 110, 118, 114, 125, 129, 138, 108, 
           120, 138, 144, 151, 159, 143, 153, 112, 120, 116, 155, 186, 144, 126, 128, 122, 151, 123, 137, 106, 
           105, 160, 127, 126, 174, 140, 148, 114, 105]

rootdir = './OUTPUT'  
class_light = 'wave_70mm_2'  
dir_data = './src_data/cwt_70mmHg'  # path for the saved data
filelist = os.listdir(rootdir)
print(filelist)
for file in filelist:
    print('file:', file)
    dataFile = rootdir + '/' + file
    save_name = os.path.basename(dataFile)[:2] 
    ppg_1 = read_mat(dataFile, class_light)
    
    ppg_list = [ppg_1[i:i + 2000] for i in range(0, len(ppg_1)-1, 400)]  # sampling frequency: 400 Hz, cut PPG to 5 segments
   

    sampling_rate = 400  # sampling frequency
    t = np.arange(0, 5, 1.0 / sampling_rate)  

    i=i+1
    print('Processing number: {}'.format(i))

    k = len(ppg_1)//400 -4

    fig = plt.figure(figsize=(7.5, 5))  
    for j in range(0,k):
        save_path = os.path.join(dir_data,  f'{str(ls_low[i]).zfill(3)+"_"+save_name + "_" +str(j)+ "_"+ str(ls_high[i]).zfill(3)}.png') 
        out_10 = TimeFrequencyCWT_2(t, ppg_list[j], save_path)

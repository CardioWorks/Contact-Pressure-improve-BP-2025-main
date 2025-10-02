# coding=utf-8
import os
import scipy.io as sio                                                                                                               # ��ȡMAT�ļ�

import pandas as pd
import scipy
from scipy import io                                                                                                                 # ��ȡVariables and Values
import numpy as np
# folder_path = 'C:/Users/DELL/Desktop/Feature_Extraction/VitalPy-main/src/vitalpython/ppg/PPGSignal/'
folder_path = './src/vitalpython/ppg/PPGSignal/'
file_list = [f for f in os.listdir(folder_path) if f.endswith('.mat')]
for file_name in file_list:
    #if file_name.endswith('.mat'):
    file_path = os.path.join(folder_path, file_name)
    print(file_name)                                                                                                                  # Check Point

    file_A = sio.loadmat(file_path)
    file_content_A = file_A['wave_30mm']             
    file_content_A = file_content_A[0]
    length_data = len(file_content_A)
    print('length_data,',length_data)                                                                                                 # Check Point

    inx = list(range(0,length_data))
    # print(inx)
    for i in range(length_data):
        inx[i] = inx[i]/400
    df = pd.DataFrame({'Time': inx,  'Value': file_content_A})

    # print(df)                                                                                                                         # Check Point
             
    datapath = ('H:/【A9】- Investgating of CP-Similarities-Experiment-etc/VitalPy-main/ppg_data_tsv/' + file_name[:-4] + '_30mm' + '.tsv')                     
    df.to_csv(datapath, index=False)
             
    file_B = open(datapath, 'r')
    file_content_B = file_B.read()
    modified_content = file_content_B.replace(',', '\t')
    file_B = open(datapath, 'w')
    file_B.write(modified_content)
    file_B.close()

    # Feature Extraction
    import pandas as pd
    from src.vitalpython.ppg.PPGSignal import  PPGSignal

    # Load a PPG signal
    wavepath_A = ('H:/【A9】- Investgating of CP-Similarities-Experiment-etc/VitalPy-main/ppg_data_tsv/' + file_name[:-4] + '_30mm' + '.tsv')
    waveform_df = pd.read_csv(wavepath_A, delimiter='\t')
    waveform_df = waveform_df.rename(columns={'Time': 't', 'Value':'ppg'})
            
    # The dataframe should have the columns 't' for time and 'ppg' for the ppg signal values.
    waveform_df = waveform_df[['t', 'ppg']]


    # Extract features
    signal = PPGSignal(waveform_df, verbose=0)
    features = signal.extract_features()

    
    wavepath_B = ('H:/【A9】- Investgating of CP-Similarities-Experiment-etc/VitalPy-main/features_txt/' + file_name[:-4] + '_30mm' + '.txt')
    filename = open(wavepath_B,'w')                                                                                                    
    
    if not hasattr(features, 'items'):
    
        pass
    else:
        for item in features.items(): 
            for k,v in features.items():
                filename.write(k+':'+str(v))
                filename.write('\n')
    filename.close()


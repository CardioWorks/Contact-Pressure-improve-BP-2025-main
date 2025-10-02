import torch
import numpy as np
import torch.nn as nn
from torch.nn import Module
from torch.nn import Conv2d
from torch.nn import Linear
from torch.nn import MaxPool2d
from torch.nn import ReLU
from torch.nn import BatchNorm2d, BatchNorm1d
from torch import flatten
import torch.nn.functional as F


class CNN(Module):
    # numChannels: Number of channels of the input image (1 for grayscale or 3 for RGB)
    def __init__(self, numChannels):
        # Call the parent constructor (i.e., Module)
        super(CNN, self).__init__()
        # initialize first group
        
        self.conv1 = Conv2d(in_channels=numChannels, out_channels=32,kernel_size=(3, 3))
        self.bn1 = BatchNorm2d(32)
        self.relu1 = ReLU()
        
        self.maxpool1 = MaxPool2d(kernel_size=(2, 2), stride=(2, 2))
        # initialize second group
        self.conv2 = Conv2d(in_channels=32, out_channels=64,kernel_size=(3, 3))
        self.bn2 = BatchNorm2d(64)
        self.relu2 = ReLU()
        
        self.maxpool2 = MaxPool2d(kernel_size=(2, 2), stride=(2, 2))
        self.conv3 = Conv2d(in_channels=64, out_channels=128, kernel_size=(3, 3))
        self.bn3 = BatchNorm2d(128)
        self.relu3 = ReLU()
        
        self.maxpool3 = MaxPool2d(kernel_size=(2, 2), stride=(2, 2))

        self.fc1 = Linear(in_features=18432, out_features=224)
        self.fc2 = Linear(in_features=224, out_features=112)

    
    def forward(self, x):
        
        x = self.conv1(x)
        x = self.bn1(x)
        x = self.relu1(x)
        
        x = self.maxpool1(x)
        
        x = self.conv2(x)
        x = self.bn2(x)
        x = self.relu2(x)
        
        x = self.maxpool2(x)
        
        x = self.conv3(x)
        x = self.bn3(x)
        x = self.relu3(x)
        
        x = self.maxpool3(x)
        print(x.shape)  
        # Flatten the output of the previous layer
        # Variable x is a multidimensional tensor
        # Flatten this tensor into a 1D list that is essentially equivalent to a single value

        output = flatten(x, 2)
        
        return output

class CNN_LSTM(nn.Module):
    def __init__(self, numChannels):
        super(CNN_LSTM, self).__init__()
        self.cnn = CNN(numChannels)
        
        self.lstm = nn.LSTM(input_size=1134, hidden_size=1134, num_layers=2, batch_first=True)
        self.dropout = nn.Dropout(p=0.5)  
        
        self.linear1 = nn.Linear(145152, 256)
        self.dropout1 = nn.Dropout(p=0.5)  
        self.linear2 = nn.Linear(256, 64)
        
        # The first parameter p represents the Dropout rate
        # When p is set to 1, it means that all neurons are discarded, and the output is all 0.
        # The second parameter inplace is a Boolean value
        # The advantage of setting it to True is that the tensors passed down from the upper-level network are modified directly 
        # and no additional variables need to be stored. 
        

        self.linear3 = nn.Linear(64,1)

    def forward(self, x):
        x = self.cnn(x)
        
        out, _ = self.lstm(x) 
        
        out = flatten(out, 1)
        
        out = self.dropout(out)
        out = self.linear1(out)  
        out = self.dropout1(out)
        out = self.linear2(out)
        out = self.linear3(out)
        output = out.squeeze(-1) 
        return output

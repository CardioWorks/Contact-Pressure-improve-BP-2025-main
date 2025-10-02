import torch
import torch.nn as nn
from torch import flatten
from torch.nn import ReLU
from torch.nn import Module
from torch.nn import Conv2d
from torch.nn import Linear
from torch.nn import MaxPool2d
from torch.nn import BatchNorm2d, BatchNorm1d
from torchvision import transforms


class ChannelAttentionModule(nn.Module):
    def __init__(self, channel, ratio=16):
        super(ChannelAttentionModule, self).__init__()
        # Use adaptive pooling to reduce the size of the map while keeping the channels unchanged.
        self.avg_pool = nn.AdaptiveAvgPool2d(1)
        self.max_pool = nn.AdaptiveMaxPool2d(1)
        self.shared_MLP = nn.Sequential(
            nn.Conv2d(channel, channel // ratio, 1, bias=False),
            nn.ReLU(),
            nn.Conv2d(channel // ratio, channel, 1, bias=False)
        )
        self.sigmoid = nn.Sigmoid()
    def forward(self, x):
        avgout = self.shared_MLP(self.avg_pool(x))
        maxout = self.shared_MLP(self.max_pool(x))
        return self.sigmoid(avgout + maxout)
class SpatialAttentionModule(nn.Module):
    def __init__(self):
        super(SpatialAttentionModule, self).__init__()
        self.conv2d = nn.Conv2d(in_channels=2, out_channels=1, kernel_size=7, stride=1, padding=3)
        self.sigmoid = nn.Sigmoid()
    def forward(self, x):
        # map size remains unchanged, channel reduction
        avgout = torch.mean(x, dim=1, keepdim=True)
        maxout, _ = torch.max(x, dim=1, keepdim=True)
        out = torch.cat([avgout, maxout], dim=1)
        
        out = self.sigmoid(self.conv2d(out))
        return out
class CBAM(nn.Module):
    def __init__(self, channel):
        super(CBAM, self).__init__()
        self.channel_attention = ChannelAttentionModule(channel)
        self.spatial_attention = SpatialAttentionModule()
    def forward(self, x):
        out = self.channel_attention(x) * x
        out = self.spatial_attention(out) * out
        return out

class CNN(Module):
    # numChannels:Number of channels of the input image (1 for grayscale or 3 for RGB)
    def __init__(self):
        super(CNN, self).__init__()
        self.conv1 = Conv2d(in_channels=3, out_channels=32,kernel_size=(3, 3),stride=1, padding=1)
        self.conv2 = Conv2d(in_channels=32, out_channels=32, kernel_size=(3, 3),stride=1, padding=1)
        self.se1 = CBAM(channel=32)
        self.relu1 = ReLU()
        self.bn1 = BatchNorm2d(32)
        self.maxpool1 = MaxPool2d(kernel_size=(2, 2), stride=(2, 2))
        self.conv3 = Conv2d(in_channels=32, out_channels=64,kernel_size=(3, 3),stride=1, padding=1)
        self.se2 = CBAM(channel=64)
        self.relu2 = ReLU()
        self.bn2 = BatchNorm2d(64)
        self.maxpool2 = MaxPool2d(kernel_size=(2, 2), stride=(2, 2))
        self.conv4 = Conv2d(in_channels=64, out_channels=96, kernel_size=(3, 3),stride=1, padding=1)
        self.se3 = CBAM(channel=96)
        self.relu3 = ReLU()
        self.bn3 = BatchNorm2d(96)
        self.maxpool3 = MaxPool2d(kernel_size=(2, 2), stride=(2, 2))
        self.conv5 = Conv2d(in_channels=96, out_channels=128, kernel_size=(3, 3),stride=1, padding=1)
        self.se4 = CBAM(channel=128)
        self.relu4 = ReLU()
        self.bn4 = BatchNorm2d(128)
        self.maxpool4 = MaxPool2d(kernel_size=(2, 2), stride=(2, 2))
        self.conv6 = Conv2d(in_channels=128, out_channels=160, kernel_size=(3, 3),stride=1, padding=1)
        self.se5 = CBAM(channel=160)
        self.relu5 = ReLU()
        self.bn5 = BatchNorm2d(160)
        self.maxpool5 = MaxPool2d(kernel_size=(2, 2), stride=(2, 2))
        self.conv7 = Conv2d(in_channels=160, out_channels=192, kernel_size=(3, 3),stride=1, padding=1)
        self.se6 = CBAM(channel=192)
        self.relu6 = ReLU()
        self.bn6 = BatchNorm2d(192)
        self.maxpool6 = MaxPool2d(kernel_size=(2, 2), stride=(2, 2))

    
    def forward(self, x):
        
        x = self.conv1(x)
        x = self.conv2(x)
        x = self.se1(x)
        x = self.relu1(x)
        x = self.bn1(x)
        x = self.maxpool1(x)
        
        x = self.conv3(x)
        x = self.se2(x)
        x = self.relu2(x)
        x = self.bn2(x)
        x = self.maxpool2(x)
        
        x = self.conv4(x)
        x = self.se3(x)
        x = self.relu3(x)
        x = self.bn3(x)
        x = self.maxpool3(x)
        
        x = self.conv5(x)
        x = self.se4(x)
        x = self.relu4(x)
        x = self.bn4(x)
        x = self.maxpool4(x)
        
        x = self.conv6(x)
        x = self.se5(x)
        x = self.relu5(x)
        x = self.bn5(x)
        x = self.maxpool5(x)
        
        x = self.conv7(x)
        x = self.se6(x)
        x = self.relu6(x)
        x = self.bn6(x)
        x = self.maxpool6(x)
        

        output = flatten(x, 2)
        return output

class a_CNN_LSTM_bi(nn.Module):
    def __init__(self, input_size,hidden_size,num_layers):
        super(a_CNN_LSTM_bi, self).__init__()
        self.cnn = CNN()
        self.hidden_size = hidden_size
        self.num_layers = num_layers
        self.lstm1 = nn.LSTM(input_size, hidden_size, num_layers, batch_first=True, bidirectional=True)  
        self.lstm2 = nn.LSTM(input_size*2, hidden_size*2, num_layers, batch_first=True, bidirectional=True)  
        self.linear1 = nn.Linear(2880*2*2,256)
        self.linear2 = nn.Linear(256,1)

    def forward(self, x):
        if not hasattr(self, '_flattened'):  
            self.lstm1.flatten_parameters()
            self.lstm2.flatten_parameters()
            setattr(self, '_flattened', True)
        x = self.cnn(x)
        batch_size = x.shape[0]
        
        out, _ = self.lstm2(out)
        
        out = flatten(out, 1)
        
        out = self.linear1(out)  
        out = self.linear2(out)
        output = out.squeeze(-1)  
        return output

data_transform = {"data": transforms.Compose([transforms.ToPILImage(),
                                                      transforms.Resize((350, 230)),
                                                      transforms.ToTensor(),  
                                                      transforms.Normalize(mean=(0.5, 0.5, 0.5), std=(0.5, 0.5, 0.5))])}

img = torch.randn(100, 3, 350, 230)

net = a_CNN_LSTM_bi(input_size=15, hidden_size=15, num_layers=3)
net(img)
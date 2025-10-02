# Created on February 26, 2023
import os
import cv2
import random
import numpy as np
from tqdm import tqdm
import matplotlib.pyplot as plt
plt.switch_backend('agg')
import torch
import torch.nn as nn
from torchvision import transforms
from torch.utils.data import DataLoader, Dataset
from sklearn import metrics
from model.CNN_LSTM import CNN_LSTM
from model.a_CNN_LSTM_2D_Bi import a_CNN_LSTM_bi


# Parameters need to be changed:

# maker = each_path.split('_')[0]  diastolic blood pressure label
# train_dataset = PPG_Dataset("./target_data/train/cwt_30mmHg/", args.width, args.height)
# val_dataset = PPG_Dataset("./target_data/val/cwt_30mmHg/", args.width, args.height)
# plt.savefig('./result/30mmHg_low_loss.png', dpi = 300, bbox_inches='tight')
# torch.save(model.state_dict(), './result/30mmHg_low_model.pth')


seed = 0
torch.manual_seed(seed)
np.random.seed(seed)
random.seed(seed)
torch.cuda.manual_seed_all(seed)


class Args:
    def __init__(self) -> None:
        self.lr = 0.001
        self.epochs = 2000
        self.t_batch_size = 90
        self.v_batch_size = 50
        self.width = 350  
        self.height = 230
        self.device = torch.device("cuda:0" if torch.cuda.is_available() else "cpu")


args = Args()



# Enter the dataset address, read the images and corresponding labels.
class PPG_Dataset(Dataset):
    # Initialize
    # def __init__(self, origin_root,mat_root, transform, step):
    def __init__(self, path, width, height):

        self.data = []
        self.label = []
        data_transform = {"data": transforms.Compose([transforms.ToPILImage(),
                                                      transforms.Resize((350, 230)),
                                                      transforms.ToTensor(),  
                                                      transforms.Normalize(mean=(0.5, 0.5, 0.5), std=(0.5, 0.5, 0.5))])}

        image_paths = sorted(list(os.listdir(path)))  # Read all images in the folder, write them to a list, and sort them.
        
        random.seed(0)
        random.shuffle(image_paths)
        for each_path in image_paths:
            file_path = os.path.join(path, each_path)
            img = cv2.imread(file_path)
            
            img = cv2.resize(img, (width, height))
            img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)  
            img_p = data_transform["data"](img)
            img_normalize = torch.unsqueeze(img_p, 0)

            image = np.array(img_normalize)
            self.data.append(image)
            maker = each_path.split('_')[-1]  
            
            maker1 = int(maker.split('.')[0])
            self.label.append(maker1)


    def __len__(self):
        return len(self.data)

    def __getitem__(self, index):
        img = self.data[index]
        tensor = torch.tensor(img)  
        data = torch.squeeze(tensor)  
        data1 = data.numpy()  
        label = self.label[index]
        return data1, label


def train():
    train_dataset = PPG_Dataset("./target_data0/train/cwt_70mmHg/", args.width, args.height)
    train_dataloader = DataLoader(dataset=train_dataset,
                                  batch_size=args.t_batch_size,
                                  shuffle=True, drop_last=True,
                                  num_workers=8,
                                  pin_memory=True)
    val_dataset = PPG_Dataset("./target_data0/val/cwt_70mmHg/", args.width, args.height)
    val_dataloader = DataLoader(dataset=val_dataset,
                                batch_size=args.v_batch_size,
                                shuffle=True, drop_last=True,
                                num_workers=8,
                                pin_memory=True)

    model = a_CNN_LSTM_bi(input_size=15, hidden_size=15, num_layers=3).to(args.device) 

    
    criterion = nn.L1Loss(reduction='mean')
    optimizer = torch.optim.Adam(model.parameters(), lr=args.lr) 

    train_epochs_loss = []
    valid_epochs_loss = []
    train_MAE = []
    val_MAE = []

    for epoch in range(args.epochs):
        model.train()
        train_label = []
        train_outputs = []
        val_label = []
        val_outputs = []
        train_epoch_loss = []
        acc, nums = 0, 0
        # =========================train=======================
        for idx, (inputs, label) in enumerate(tqdm(train_dataloader)):
            inputs = inputs.to(args.device)
            
            label = label.to(args.device)
            label = label.to(torch.float)  
            
            outputs = model(inputs)
            optimizer.zero_grad()
            
            t_loss = criterion(outputs, label)
            t_label = label.tolist()
            t_outputs = outputs.tolist()
            
            t_loss.backward()
            
            optimizer.step()
            train_epoch_loss.append(t_loss.item())
            train_label.extend(t_label)
            train_outputs.extend(t_outputs)

        train_true = np.array(train_label)
        train_pred = np.array(train_outputs)
        train_mae = metrics.mean_absolute_error(train_true, train_pred)
        train_MAE.append(train_mae)  # Calculate MAE
        train_epochs_loss.append(np.average(train_epoch_loss))
        print("train MAE = {:.3f}, loss = {}".format(train_mae, np.average(train_epoch_loss)))
        # =========================val=========================
        with torch.no_grad():
            
            # During training, the network mode is set to train, i.e., model.train()
            # During testing, the network mode is set to eval, i.e., model.eval()
            
            model.eval()
            val_epoch_loss = []
            acc, nums = 0, 0

            for idx, (inputs, label) in enumerate(tqdm(val_dataloader)):
                inputs = inputs.to(args.device)
                label = label.to(args.device)
                label = label.to(torch.float)  
                outputs = model(inputs)
                v_loss = criterion(outputs, label)
                val_epoch_loss.append(v_loss.item())

                v_label = label.tolist()
                v_outputs = outputs.tolist()
                val_label.extend(v_label)
                val_outputs.extend(v_outputs)

            val_true = np.array(val_label)
            val_pred = np.array(val_outputs)
            val_mae = metrics.mean_absolute_error(val_true, val_pred)
            val_MAE.append(val_mae)  # Calculate MAE
            valid_epochs_loss.append(np.average(val_epoch_loss))

            print("epoch = {}, valid MAE = {:.2f}, loss = {}".format(epoch, val_mae, np.average(val_epoch_loss)))



    # =========================plot==========================
    plt.figure(figsize=(12, 4))
    plt.subplot(121)
    plt.plot(train_epochs_loss[:])
    plt.title("train_loss")
    plt.subplot(122)
    plt.plot(train_epochs_loss, '-', label="train_loss")
    plt.plot(valid_epochs_loss, '-', label="valid_loss")
    plt.title("epochs_loss")
    plt.legend()
    plt.savefig('./result0/70mmHg_high_loss.png', dpi = 300, bbox_inches='tight')
    #plt.savefig('./result0/70mmHg_low_loss.png', dpi = 300, bbox_inches='tight')
    #plt.show()
    # =========================save model=====================
    torch.save(model.state_dict(), './result0/70mmHg_high_model.pth')
    #torch.save(model.state_dict(), './result0/70mmHg_low_model.pth')





if __name__ == '__main__':
    train()
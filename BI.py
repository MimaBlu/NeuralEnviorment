#import pandas as pd 
#import numpy as np
# import ursina 
import torch 
import torch.nn as nn 
# import sys
# import os
import torch.optim as optim
#import matplotlib 

## Goal of the Simple Brain 
# we want it to walk 
# we need to define its controls
#  We need to define its priorities 

SB_H1_size, SB_H2_size, SB_Outcomes = 30, 20, 10 
Organism_1_SB_File = "SB_1save.pt"


inputs = torch.randn(1,10, requires_grad=True)
Num_Inp = inputs.shape[1]

class SimpleBrain (nn.Module): 
    def __init__(self, inputs, SB_H1_size, SB_H2_size, SB_Outcomes):
        super(SimpleBrain, self).__init__()
        self.activation = nn.ReLU()
        self.layer1 = nn.Linear(in_features=inputs, out_features=SB_H1_size)
        self.layer2 = nn.Linear(in_features=SB_H1_size, out_features=SB_H2_size)
        self.layer3 = nn.Linear(in_features=SB_H2_size, out_features=SB_Outcomes)

    def intialInput(self, Size_of_H1, Number_Of_Inputs):
        w = torch.randn(Size_of_H1, Number_Of_Inputs) 
        torch.save(w, "SB_1save.pt")
        return w
    
    def retrieve_weights(self, weight_file): 
        w = torch.load(weight_file)
        return w
    
    def seek_weights(self, Organism_1_SB_File, SB_H1_size, SB_Outcomes):
        try:
            weights = sb.retrieve_weights(Organism_1_SB_File)
        except: 
            weights = None
        
        if weights == None:
            Verification = input(str(f'weights are {weights}, process has failed would you like to re-initalize?(y/n)')).lower()
            if Verification == "y":
                weights = sb.intialInput(SB_H1_size, SB_Outcomes)
            if Verification == "n":
                print("quitting program")
                exit()
        try: 
            print(weights)
            return weights
        except: 
            print("error: weight initalization")
            pass 

    def forward(self, data): 
         data = self.layer1(data)
         data = self.activation(data)
         data = self.layer2(data)
         data = self.activation(data)
         data = self.layer3(data)
         return data 



sb = SimpleBrain(
    inputs=Num_Inp, 
    SB_H1_size=SB_H1_size, 
    SB_H2_size=SB_H2_size, 
    SB_Outcomes=SB_Outcomes
)


Outcome = sb(inputs)
print(Outcome)

#weights = sb.seek_weights(Organism_1_SB_File, SB_H1_size, SB_Outcomes)
## call rabit controls and visuals --> 
# Surrounding_Variables = gather_VisEco(species ID)
#sb.foward()

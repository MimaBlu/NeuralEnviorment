#import pandas as pd 
#import numpy as np
# import ursina 
import torch 
import torch.nn as nn 
import sys
import os
#import matplotlib 

## Goal of the Simple Brain 
# we want it to walk 
# we need to define its controls
#  We need to define its prioities 

SB_H1_size, SB_H2_size, SB_Outcomes = 30, 20, 10 
Organism_1_SB_File = "SB_1save.pt"

class SimpleBrain (nn.Module): 
    def __init__(self):
        pass
    
    def intialInput(self, Size_of_H1, Number_Of_Inputs):
        w = torch.randn(Size_of_H1, Number_Of_Inputs) 
        torch.save(w, "SB_1save.pt")
        return w
    
    def retrieve_weights(self, weight_file): 
        w = torch.load(weight_file)
        return w


sb = SimpleBrain()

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

except: 
    print("error: weight initalization")

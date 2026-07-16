# NeuralEnviorment.py
How do Neural networks behave inside a everchanging space / environment ?  Most importantly how do they react to each other ?


Pre - design Structure 

Enviorment
|
|-- Visuals (Matpltlab / Pygame)    ~    will work directly with ALL Modules 
|   |
|   |- Neural Networks and change is monitered 
|   |- Enviorment and obsticles  
|   |
|
|
|-- Organism (Pytorch)    ~    will work directly will ALL Modules 
|   |
|   |- Class creating a standard organism, mutants will occur within the enviorment and external factors 
|   |- prebuilt S_factor --> this will be the organism "Primal Urge". Example, A very high S_factor 0-100 to live 
|   |- 6 Types of Specialty Organisms --> detail at bottom (2)
|   |-
|   |-
|
|
|-- Ecosystems Rules and Surroundings (Python?)    ~    will work directly Organisms and Enviornment
|   |
|   |- Genetic variations will vary around 1-3 (S_factors) 
|   |   |- Genetic Variations can always be varied as well
|   |   |- 
|   |   |- 
|   |   |- 
|   |   |- 
|   |   |- 
|   
|-- Info and Knowledge Base (Csv and Pandas)    ~    will work directly Organisms and Enviornment 
    |
    |
    |
    |



Project Details
1) 
The Enviornment will be made of all types of regions 
    - Mountainous 
        * Slow, Rough terrain for all species to traverse 
        * River Starting Point 
    - Plains
        * Neutral
    - Forest 
        * Plants, food, Slower terrain, but prosperous 
    - River
        * All must approach the river in order to drink  



2) 
The ecosystem will be comprised of 6 total creatures 
    - Basic species H (simple Herbivore) No special Mutants, its a Pacifist, prioritizing survival and offspring
    - Basic species C (simple Carnivore) No special Mutants, its a predator, prioritizing survival and offspring
    - Species 1 (M) Mutant : Excels in rough terrain much faster, less likely to get injuried from hieghts and more likely to go off steep edges 
    - Species 2 (a) Mutant : 
    - Species 3 (a) Mutant : 
    - Species 4 (Hive) Mutant : Small weak Creatures, HOWEVER, all neural networks are connected via one node(Idea needs work)
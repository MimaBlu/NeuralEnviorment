# NeuralEnviorment.py
How do Neural networks behave inside a everchanging space / environment ?  Most importantly how do they react to each other ?


        !! Pre-estimate is project will be around ten verisons to approach all goals and questions to be answered !!

V1 Target, 
most the concepts are undecided but I have an idea as for what to do I want to see how the map will work first and see how Ill 
Implement the species, survival tactics, and how the NNs will interact! Which is the whole target.
Plan for V1 --> 
    - Map of 250x250
    - Basic Objects and overall layout 
    - Species H, the basic Herbovoire 
Goal as of now create a foraging agent using an NN, ONE organism on a plane 

V1 Product,
End Result: Loaded map 100x100 better then I envision
Creation Report - Decortive designs were vibecoded but all else and logic of map was personally 
                  designed, Ive spent to much time on visuals and Im too eager for end results of
                  interacting NNs and how I'll impletement their co-existence.
V2 should expect the following goals and updates --->
- better optimization for map 
- organism with food, thirst, and sexual desire
- NN design and impletement can begin 
- Blueprint for the simple brain 
- better camera spawnpoint so movablity is convienent 

    ||
    ||
    ||  <---- Wait this is freaking cool
    ||
    \/

V2 target, 


Pre - design Structure 

Enviorment
|
|-- Visuals (Matpltlab / Pygame)    ~    will work directly with ALL Modules 
|   |
|   |- Neural Networks and change is monitered 
|   |- Enviorment and obsticles  
|   |- Ticks as in seconds (Date of Sim) (4)
|   |- Details of map as (3)
|
|
|-- Organism (Pytorch)    ~    will work directly will ALL Modules 
|   |
|   |- Class creating a standard organism, mutants will occur within the enviorment and external factors 
|   |- prebuilt S_factor --> this will be the organism "Primal Urge". Example, A very high S_factor 0-100 to live 
|   |   |- This will be an input of the organism and will have a VERY high pull on a deciding factor of what to do 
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
|   |   
|   |--Enviornment
|   |   |- Sensory of ~ 10 tiles 
|   |   |- random bush(food) placement / spawn once consumed, max --> 150 bushes 
|   |   |- Calories species can sprint(hunt mode) and burn through there hunger/thrist 1.5x quicker while prey stay constant 
|   |   |- 
|   
|-- Info and Knowledge Base (Csv and Pandas)    ~    will work directly Organisms and Enviornment 
    |- Stores a organisms brain one csv per species, when a species is killed it'll be removed and replace via offspring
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
    - Basic species C (simple Carnivore) No special Mutants, its a predator, prioritizing survival and offspring --> foxes
    - Species 1 (M) Mutant : Excels in rough terrain much faster, less likely to get injuried from hieghts and more likely to go off steep edges 
    - Species 2 (B) Mutant : Largest neural network and most intelligent speices, slightly below average in everything else 
    - Species 3 (A) Mutant : Amphibian Creature 
    - Species 4 (Hive) Mutant : Small weak Creatures, HOWEVER, all neural networks are connected via one node(Idea needs work)
These six will comprise of a food web

3) 
A large 250x250 tile map with 
    - River 
    - Mountains 
    - Trees
    - Berry Bushes (potientally some posionous for a side expieriment)
    - Plains with buff to all sensory abbtributes (not hardcoded incase birth inside region)

4) 
All species will decide to do subconsciously, hardcode, and the neural network will be overseeing to step in when a decision must be taken
 -- There are many ways to approach this neural choices may cost more calories some may become more efficent and an intelligent species may arise 
Cons however this leans away from sentiment and learning behavior but still might provide interesting results and give optimized performances 


Issues / Problems to be addresed 

1) 
what if a good mutation happens just the model hasnt learnt to correctly use and is using old data to use that newly accquired skill
    - We'll let survival be the deciding factor

2) Computing Power is gonna be treacherous 
    - Must find a way to optimize the math and processing (look at detail 4, Idea 1)
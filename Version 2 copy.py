import numpy as np
import glob 

# Calculation Part

#Getting values
ee_i_constants = {
    290: 0.0150,
    295: 0.0817, 
    300: 0.2874, 
    305: 0.3278, 
    310: 0.1864, 
    315: 0.0839, 
    320: 0.0180
}

file_list = glob.glob("*.txt")

for filename in file_list:
    data = np.genfromtxt(filename, skiprows=7, usecols=(0, 1))
      
    wavelengths = data[:, 0]
    absorbances = data[:, 1]
    wl_rounded = np.round(wavelengths).astype(int)
            
    spf_sum = 0
    for wl, ee_i in ee_i_constants.items():
        find_eei = (wl_rounded == wl)
        if np.any(find_eei):
            abs_avg = np.mean(absorbances[find_eei])
            spf_sum += ee_i * abs_avg 
    final_spf = 10 * spf_sum
            
    print('For',filename, ', the SPF Value is',final_spf)

#Calculating 95% CI
import scipy.stats as st

data = np.array([
    [2, 3, 4],
    [5, 6, 7],
    [8, 9, 10],
    [11, 12, 13],
    [14, 15, 17],
    [18, 19, 20],
    [21, 22, 23]
])

n = data.shape[1]  
df = n - 1        
t = 4.303

means = np.mean(data, axis=1)
sds = np.std(data, axis=1, ddof=1)

margin = t*sds / np.sqrt(n)

for i in range(len(data)):
    m = means[i]
    err = margin[i]
    print('For the',i,'set, the 95% CI value is', m,'±',err)


# Graphing Part

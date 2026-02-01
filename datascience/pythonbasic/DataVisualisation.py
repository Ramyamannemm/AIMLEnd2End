import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
sns.set_theme(style='whitegrid')
x=np.linspace(0,10,100)
y=np.sin(x)
plt.plot(x,y,label="sineWave")
plt.title("this is sine wave")

try:
       plt.show()
except Exception as e:
    func_name, line_no=get_err_info()
    print(f"----Error detected")
    print(f"function name : {func_name}")
    print(f"line no:{line_no}")
    

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# monthes = np.arange(1,37)

# qi = 800
# D = .03

# rate = qi * np.exp(-D *monthes)

# print(rate[23])

# ------------------------------------------------------

monthes = np.arange(1,37)

well = { "A" : [1000,.05],
        "B": [800,.03],
        "C" :[500,.08]

        }

data = pd.DataFrame({"month" : monthes})

for name ,[qi,D] in well.items():
    data[name] = qi * np.exp(-D *monthes)

plt.plot(monthes,data["A"],label="Well A ")
plt.plot(monthes,data["B"],label="Well B ")
plt.plot(monthes,data["C"],label="Well C ")

plt.title("Well Production")
plt.xlabel("monthes")
plt.ylabel("oil rate bbl / day")
plt.legend()
plt.yscale("log")
plt.show()

# Auto-generated EDA code
import pandas as pd, matplotlib.pyplot as plt, seaborn as sns, re
df = pd.read_csv('data/drugs_side_effects_cleaned.csv')
plt.hist(df['rating'], bins=20); plt.title('Ratings'); plt.show()
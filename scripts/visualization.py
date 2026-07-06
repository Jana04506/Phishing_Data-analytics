import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("../data/cleaned_phishing_dataset.csv")

# 1. Result Distribution
plt.figure(figsize=(6,4))
df['Result'].value_counts().plot(kind='bar')
plt.title("Phishing vs Legitimate Websites")
plt.savefig("../visuals/result_distribution.png")
plt.close()

# 2. URL Length
plt.figure(figsize=(6,4))
df['URL_Length'].value_counts().plot(kind='bar')
plt.title("URL Length Analysis")
plt.savefig("../visuals/url_length.png")
plt.close()

# 3. SSL Analysis
plt.figure(figsize=(6,4))
df['SSLfinal_State'].value_counts().plot(kind='bar')
plt.title("SSL Final State")
plt.savefig("../visuals/ssl_analysis.png")
plt.close()

# 4. Domain Registration Length
plt.figure(figsize=(6,4))
df['Domain_registeration_length'].value_counts().plot(kind='bar')
plt.title("Domain Registration Length")
plt.savefig("../visuals/domain_registration.png")
plt.close()

# 5. Age of Domain
plt.figure(figsize=(6,4))
df['age_of_domain'].value_counts().plot(kind='bar')
plt.title("Age of Domain")
plt.savefig("../visuals/domain_age.png")
plt.close()

print("All Charts Generated Successfully!")
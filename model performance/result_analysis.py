import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


df_result = pd.read_excel('performance_log.xlsx')
teams = df_result.iloc[:,0].to_numpy().astype(int)


# MODEL2 ANALYSIS
model2_mean_original_reward = df_result.iloc[:,3].to_numpy()
model2_mean_original_reward = np.clip(model2_mean_original_reward, a_min=-200, a_max=-120)
min_val, max_val = np.min(model2_mean_original_reward), np.max(model2_mean_original_reward)
model2_score_fraction = (model2_mean_original_reward - min_val)/(max_val - min_val)

model2_max_score = 6
model2_performance_score = np.round(model2_max_score*model2_score_fraction, 2)

model2_nsteps = df_result.iloc[:,2].to_numpy()
df_result_model2 = pd.DataFrame({'Teams':teams, 'Score Fraction':model2_score_fraction, 'Nsteps':model2_nsteps})
df_result_model2 = df_result_model2[df_result_model2['Score Fraction']<0.2]


# MODEL3 ANALYSIS
model3_mean_reward = df_result.iloc[:,6].to_numpy()
min_val, max_val = np.min(model3_mean_reward), np.max(model3_mean_reward)
model3_score_fraction1 = (model3_mean_reward - min_val)/(max_val - min_val)

model3_mean_success = df_result.iloc[:,7].to_numpy()
min_val, max_val = np.min(model3_mean_success), np.max(model3_mean_success)
model3_score_fraction2 = (model3_mean_success - min_val)/(max_val - min_val)

model3_score_fraction = (model3_score_fraction1+model3_score_fraction2)/2

model3_max_score = 11
model3_performance_score = np.round(model3_max_score*model3_score_fraction, 2)


model3_nsteps = df_result.iloc[:,5].to_numpy()
df_result_model3 = pd.DataFrame({'Teams':teams, 'Score Fraction':model3_score_fraction, 'Nsteps':model3_nsteps})
df_result_model3 = df_result_model3[df_result_model3['Score Fraction']<0.2]


# MODEL4 ANALYSIS
model4_mean_reward = df_result.iloc[:,10].to_numpy()
min_val, max_val = np.min(model4_mean_reward), np.max(model4_mean_reward)
model4_score_fraction1 = (model4_mean_reward - min_val)/(max_val - min_val)

model4_mean_success = df_result.iloc[:,11].to_numpy()
min_val, max_val = np.min(model4_mean_success), np.max(model4_mean_success)
model4_score_fraction2 = (model4_mean_success - min_val)/(max_val - min_val)

model4_score_fraction = (model4_score_fraction1+model4_score_fraction2)/2

model4_max_score = 17
model4_performance_score = np.round(model4_max_score*model4_score_fraction, 2)


model4_nsteps = df_result.iloc[:,9].to_numpy()
df_result_model4 = pd.DataFrame({'Teams':teams, 'Score Fraction':model4_score_fraction, 'Nsteps':model4_nsteps})
df_result_model4 = df_result_model4[df_result_model4['Score Fraction']<0.2]



# Compiling all scores into one dataframe
df_performance_score = pd.DataFrame({'Team No':teams, 'Model 2':model2_performance_score, 'Model 3':model3_performance_score, 'Model 4':model4_performance_score})
df_performance_score.to_excel('performance_score.xlsx', index=False)
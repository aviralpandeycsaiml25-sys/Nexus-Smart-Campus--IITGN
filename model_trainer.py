import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
import joblib # This saves the 'brain' so you can use it in your website

# 1. Load the data you generated
df = pd.read_csv('campus_data.csv')

# 2. Pre-processing (Computers hate words, they love numbers)
# We turn 'Library' into '1', 'Mess' into '2', etc.
le_loc = LabelEncoder()
df['location_id'] = le_loc.fit_transform(df['location'])

# 3. Define X (Inputs) and y (What we want to predict)
# We want to use Hour, Day, and Location to predict Occupancy
X = df[['hour', 'day', 'location_id']]
y = df['occupancy_pct']

# 4. Train the 'Brain'
print("Training the Brain... please wait...")
model = RandomForestRegressor(n_estimators=100, random_state=42)
model.fit(X, y)

# 5. Save everything so the Website can use it later
joblib.dump(model, 'occupancy_model.pkl')
joblib.dump(le_loc, 'location_encoder.pkl')

print("Step 2 Complete! 'occupancy_model.pkl' is ready to power your website.")
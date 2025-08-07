import joblib

model = joblib.load('model.pkl')
print(model)
#load means unpickle the model.pkl file
#into its original format
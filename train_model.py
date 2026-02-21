import pandas as pd
from sklearn.tree import DecisionTreeClassifier
import pickle
import os

def train():
    # Simple dataset matching the features: Am_I_Hungry, Is_It_Weekend
    data = {
        'Am_I_Hungry': [1, 0, 1, 0, 1, 0, 1, 0],
        'Is_It_Weekend': [1, 1, 0, 0, 1, 0, 0, 1],
        'Eat_Out': [1, 0, 1, 0, 1, 0, 0, 0]  # Target variable
    }
    
    df = pd.DataFrame(data)
    X = df[['Am_I_Hungry', 'Is_It_Weekend']]
    y = df['Eat_Out']
    
    model = DecisionTreeClassifier()
    model.fit(X, y)
    
    # Save the model
    with open('decision_tree_model.pkl', 'wb') as f:
        pickle.dump(model, f)
    
    print("Model trained and saved to decision_tree_model.pkl")

if __name__ == "__main__":
    train()
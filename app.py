import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

st.set_page_config(page_title="Cuisine Classifier App", page_icon="🍽️", layout="wide")


st.title("🍽️ Restaurant Cuisine Classifier Web App")
st.markdown("""
This web app analyzes restaurant data, trains a Machine Learning model, and predicts the cuisine of a restaurant based on its features.
""")

st.sidebar.header("1. Upload Dataset")
uploaded_file = st.sidebar.file_uploader("Upload your 'Dataset.csv' file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    
    st.write("### 🔍 Dataset Preview")
    st.dataframe(df.head())

    st.sidebar.header("2. Model Training")
    if st.sidebar.button("Train Machine Learning Model"):
        with st.spinner("Cleaning data and training model..."):
            
    
            df = df.dropna(subset=['Cuisines'])
            df['Aggregate rating'] = df['Aggregate rating'].fillna(df['Aggregate rating'].median())
            df['Average Cost for two'] = df['Average Cost for two'].fillna(df['Average Cost for two'].median())
    
            df['Primary_Cuisine'] = df['Cuisines'].apply(lambda x: str(x).split(',')[0].strip())
            
            top_cuisines = df['Primary_Cuisine'].value_counts().nlargest(10).index
            df = df[df['Primary_Cuisine'].isin(top_cuisines)]

            features = ['Average Cost for two', 'Has Table booking', 'Has Online delivery', 'Price range', 'Aggregate rating', 'Votes']
            X = df[features].copy()
            y = df['Primary_Cuisine']
       
            X['Has Table booking'] = X['Has Table booking'].map({'Yes': 1, 'No': 0})
            X['Has Online delivery'] = X['Has Online delivery'].map({'Yes': 1, 'No': 0})
            
      
            le = LabelEncoder()
            y_encoded = le.fit_transform(y)
           
            X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, random_state=42)
            scaler = StandardScaler()
            X_train[['Average Cost for two', 'Votes']] = scaler.fit_transform(X_train[['Average Cost for two', 'Votes']])
            X_test[['Average Cost for two', 'Votes']] = scaler.transform(X_test[['Average Cost for two', 'Votes']])
    
            model = RandomForestClassifier(n_estimators=100, random_state=42, class_weight='balanced')
            model.fit(X_train, y_train)
            
            y_pred = model.predict(X_test)
            acc = accuracy_score(y_test, y_pred)
            
            st.success(f"✅ Model Trained Successfully! **Overall Accuracy: {acc * 100:.2f}%**")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.write("### 📊 Confusion Matrix")
                fig, ax = plt.subplots(figsize=(8, 6))
                cm = confusion_matrix(y_test, y_pred)
                sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
                            xticklabels=le.classes_, yticklabels=le.classes_, ax=ax)
                plt.xlabel('Predicted Cuisine')
                plt.ylabel('Actual Cuisine')
                st.pyplot(fig)
                
            with col2:
                st.write("### 🔮 Predict a New Restaurant")
                st.markdown("Enter details below to let the AI guess the cuisine:")
      
                with st.form("prediction_form"):
                    p_cost = st.number_input("Average Cost for Two", min_value=0, value=500)
                    p_table = st.selectbox("Has Table Booking?", ["Yes", "No"])
                    p_del = st.selectbox("Has Online Delivery?", ["Yes", "No"])
                    p_price = st.selectbox("Price Range (1-4)", [1, 2, 3, 4])
                    p_rating = st.slider("Aggregate Rating", 0.0, 5.0, 3.5)
                    p_votes = st.number_input("Total Votes", min_value=0, value=50)
                    
                    submit_button = st.form_submit_button(label="Predict Cuisine")
                    
                    if submit_button:
                       
                        val_table = 1 if p_table == "Yes" else 0
                        val_del = 1 if p_del == "Yes" else 0
                        
                        input_df = pd.DataFrame([[p_cost, val_table, val_del, p_price, p_rating, p_votes]], columns=features)
                        input_df[['Average Cost for two', 'Votes']] = scaler.transform(input_df[['Average Cost for two', 'Votes']])

                        prediction = model.predict(input_df)
                        predicted_cuisine = le.inverse_transform(prediction)[0]
                        
                        st.info(f" The Machine Learning Model predicts: **{predicted_cuisine}**")

else:
    st.info("👈 Please upload your 'Dataset.csv' file in the sidebar to get started.")
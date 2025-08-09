import pandas as pd
from flask import Flask,jsonify,request
# from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import joblib
import xgboost
from config.db import connect_db
from model.positive import positive_reivew
from model.negative import negative_review

app=Flask(__name__)
connect_db()
data=pd.read_csv("movie_review.csv")
# print(data.head())
vectorizer=CountVectorizer()
data['tag']=data['tag'].map({'pos':1,'neg':0})
x=vectorizer.fit_transform(data['text'])
y=data['tag']
x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.3,random_state=30)
# model=LogisticRegression()
model=xgboost.XGBClassifier(use_label_encoder=False, eval_metric='logloss')
model.fit(x_train,y_train)
y_pred=model.predict(x_test)
joblib.dump(model,'modell.pkl')
joblib.dump(vectorizer,'vectorizerf.pkl')

@app.route('/',methods=['POST'])
def home():
    data=request.get_json()
    vectorizer=joblib.load('vectorizerf.pkl')
    model=joblib.load('modell.pkl')
    review_ve=vectorizer.transform([data["review"]])
    prediction=model.predict(review_ve)
    probabi=model.predict_proba(review_ve)[0][prediction]
    if(prediction==1):
        # return 'positive'
        positive_reivew(review=data['review']).save()
        return jsonify({'review':'positive','score':str(probabi)})
    else:
        # return 'negative'
        negative_review(review=data['review']).save()
        return jsonify({'review':'negative','score':str(probabi)})

@app.route('/positive',methods=['GET'])
def get_positive():
    total_pos=[]
    data=positive_reivew.objects()
    for i in data:
        total_pos.append(i.review)
    #print(data[0]("review"))
    return jsonify({"message":"all positive fetched","data":total_pos})

@app.route('/negative',methods=['GET'])
def get_negative():
    total_neg=[]
    data=negative_review.objects()
    for i in data:
        total_neg.append(i.review)
    #print(data[0]("review"))
    return jsonify({"message":"all negative fetched","data":total_neg})
app.run(debug=True)
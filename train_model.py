import pickle
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
#Load dataset
iris=load_iris()
X=iris.data
Y=iris.target
#Split dataset
X_train,X_test,Y_train,Y_test=train_test_split(
  X,Y,test_size=0.2,random_state=42
)
#create and train model
model=LogisticRegression(max_iter=200)
model.fix(X_train,Y_train)
#Evaluate model
predictions=model.predict(X_test)
accuracy-accuracy_score(Y_test,predictuions)
print("Model Accuracy:",accuracy)
#Save model
with open("iris_model.pkl","wb") as file:
  pickle.dump(model,file)
prict("Model saved successfully!")

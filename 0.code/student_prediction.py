from sklearn.tree import DecisionTreeClassifier

#training inputs
X=[[1],[2],[3],[4],[5],[6]]

#expected outputs
y = [0,0,0,1,1,1]

#create the model
model = DecisionTreeClassifier(random_state=42)

#train the model
model.fit(X,y)

#make a prediction
prediction = model.predict([[4.5]])

if prediction[0] == 1:
    print("Pass")
else:
    print("Fail")
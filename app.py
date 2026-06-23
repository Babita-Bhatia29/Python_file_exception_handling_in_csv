from flask import Flask,render_template,request,jsonify
import os
import pandas as pd



app=Flask(__name__)



#define your endpoint here
@app.route('/', methods=['GET'])
def home():
    return render_template('form.html')

@app.route('/upload', methods=['POST'])
def get_data():


    file=request.files['file']

    print("content",request.files)
    print("file contents:", file)


   
    
    if file.filename.endswith('.csv'):
        path="userfile/"+file.filename
        file.save(path)
        
        ##read file
        df=pd.read_csv("userfile/titanic.csv")
        print(df.head())

        ##basic stats: min, max,count,average
        minimum_fare=float(df['Fare'].min())
        maximum_fare=float(df['Fare'].max())
        count_fare=float(df['Fare'].count())
        average_fare=float(df['Fare'].mean())

        response ={ "Min Fare":minimum_fare,
                   "Max Fare":maximum_fare,
                   "Count of Fare":count_fare,
                   "Average Fare":average_fare}
        return jsonify(response)
 


        

    else:
        return "Upload a Csv file only"

    


if __name__=='__main__':
    app.run(debug=True, use_reloader=False)
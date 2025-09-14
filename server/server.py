from flask import Flask,request,jsonify
import util

app = Flask(__name__)

@app.route('/get_location_name', methods=['GET'])
def get_location_name():
    response = jsonify({
        'locations': util.get_locations()
    })
    response.headers.add('Access-Control-Allow-Origin', '*')

    return response

@app.route('/predict_home_price', methods=['GET','POST'])
def predict_home_price():
    location = request.form['location']
    size = int(request.form['size'])
    total_sqft = float(request.form['total_sqft'])
    bath = int(request.form['bath'])

    response = jsonify({
        'estimated_price': util.get_estimated_price(location, size, total_sqft, bath)
    })

    response.headers.add('Access-Control-Allow-Origin', '*')

    return response

if __name__ == '__main__':
    print("server for flask is started......")
    util.load_saved_artifacts()
    app.run(debug=True)

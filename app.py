from flask import Flask,request,jsonify
import json
import uuid


app = Flask(__name__)

def read_file()->list:
    """This function is for reading a json file"""
    
    with open("users.json","r") as file:
        data = json.load(file)
        return data
    
def write_file(data:list)->None:
    """This function is used for write in json file
    Args:
        data(list): It is the list of users"""

    with open("users.json","w") as file:
            json.dump(data,file,indent=4)
 
@app.route('/users',methods=['GET'])
def get_user()->dict:
    """This functin user for retrive user from JSON file"""
    try:
        data = read_file()
        return jsonify({"users":data}),200
        
    except FileNotFoundError:
        
        return jsonify({"users":[]}),200
    
    except json.JSONDecodeError:
        
        return jsonify({"error": "Internal server error"}), 500
    

@app.route('/users',methods=['POST'])

def add_user()->dict:
    """This function is for Add new user in JSON file"""

    try:
        
        file_data = read_file()
            
        
    except FileNotFoundError:
        
        file_data = []
    
    except json.JSONDecodeError:
        
        return jsonify({"error": "Internal server error"}), 500

    data = request.get_json()
    
    # Validate data exists
    if not data:
        return jsonify({"error": "Request body required"}), 400
    
    # Validate required fields
    if 'name' not in data:
        return jsonify({"error": "Missing 'name' field"}), 400
    
    if 'age' not in data:
        return jsonify({"error": "Missing 'age' field"}), 400
    
    
    if 'email' not in data:
        return jsonify({"error": "Missing 'email' field"}), 400
    
    # Now safe to access
    name = data['name']
    age = data['age']
    email = data['email']

    gen_uuid = uuid.uuid4()

    user = {'id':str(gen_uuid),'name':name,'age':age,'email':email}

    file_data.append(user)

    try:
        write_file(file_data)
        return jsonify({"User created successfully":user}),201
      
    except FileNotFoundError:
        
        return jsonify({"message":"File not found"}),200
    
    except json.JSONDecodeError:
        
        return jsonify({"error": "Internal server error"}), 500
    

@app.route('/users/<string:user_id>',methods=['GET'])
def get_single_user(user_id:str)->dict:
    """This functin user for retrive user from JSON file
    Args:
        user_id(str):User id of user in uuid format"""

    try:
        uuid.UUID(user_id)
    except ValueError:
        return jsonify({"error": "Invalid UUID format"}), 400
    try:
        
        data = read_file()
        count=0
        for user in data:
            if user['id'] == str(user_id):
                count+=1
                return jsonify({"user":user}),200
        if count==0:
            return jsonify({"message":"User Not found"}),404
        
    except FileNotFoundError:
        
        return jsonify({"message":"File not found"}),404
    
    except json.JSONDecodeError:
        
        return jsonify({"error": "Internal server error"}), 500
    
@app.route('/users/<string:user_id>',methods=['PATCH'])
def update_user(user_id:str)->dict:
    """This functin user for Update user from JSON file partially.
    
    This function validate userid and compare the data with given user
    id and parse the request data and validate the the data and then 
    update the data as per the request.
    
    Args:
        user:id(str):user id which needs to be updated."""

    try:
        uuid.UUID(user_id)
    except ValueError:
        return jsonify({"error": "Invalid UUID format"}), 400
    
    try:
        
        read_data = read_file()
        count=0
        for user in read_data:
            if user['id'] == str(user_id):
                count+=1
                update_user = user
                read_data.remove(user)

        if count == 0:
            return jsonify({"Message":"User Not found"}),404
            
    except FileNotFoundError:
        
        return jsonify({"message":"File not found"}),404
    
    except json.JSONDecodeError:
        
        return jsonify({"error": "Internal server error"}), 500
       
      
    data = request.get_json()
    
    # Validate data exists
    if not data:
        return jsonify({"error": "Request body required"}), 400
    
    if 'name' in data:
        name = data['name']
        update_user['name']=name

    if 'age' in data:
        age = data['age']
        update_user['age']=age

    if 'email' in data:
        email = data['email']
        update_user['email']=email

    read_data.append(update_user)

    try:
        write_file(read_data)
        return jsonify({"User Update successfully":update_user}),201
      
    except FileNotFoundError:

        return jsonify({"message":"File not found"}),200
    
    except json.JSONDecodeError:
        
        return jsonify({"error": "Internal server error"}), 500
    

@app.route('/users/<string:user_id>',methods=['DELETE'])
def delete_user(user_id:str)->dict:
    """This functin user for Delete user from JSON file
    Args:
        user_id:User id of user in uuid format"""

    try:
        uuid.UUID(user_id)
    except ValueError:
        return jsonify({"error": "Invalid UUID format"}), 400
    try:
        
            read_data = read_file()
            count=0
            for user in read_data:
                if user['id'] == str(user_id):
                    
                    read_data.remove(user)
                    
                    count+=1
                    
            if count==0:
                return jsonify({"message":"User Not found"}),404
        
    except FileNotFoundError:
        
        return jsonify({"message":"File not found"}),404
    
    except json.JSONDecodeError:
        
        return jsonify({"error": "Internal server error"}), 500
    
    
    try:
        
        write_file(read_data)
        return jsonify({"Message":"User Deleted successfully"}),200

      
    except FileNotFoundError:
       
        return jsonify({"message":"File not found"}),200
    
    except json.JSONDecodeError:
        
        return jsonify({"error": "Internal server error"}), 500
    


if __name__ == "__main__":
    app.run(debug=True)
    
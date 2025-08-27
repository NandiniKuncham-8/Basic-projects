from flask import Flask,request,render_template,jsonify
app=Flask(__name__)
@app.route("/")
def home():
    return render_template("index.html",result=None)
@app.route("/calculate",methods=["POST"])
def calculate():
    a=float(request.form["a"])
    b=float(request.form["b"])
    op=request.form["op"]
    result=0.0
    if op=='+':
        result=a+b
    elif op=='-':
        result=a-b
    elif op=='*':
        result=a*b
    elif op=='/':
        result=a/b
    else:
        result="Invalid operator"
    return jsonify({"result": result})
if __name__=="__main__":
    app.run(debug=True)

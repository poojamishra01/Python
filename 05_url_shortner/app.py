from flask import Flask , request, redirect ,render_template
import random
import string
from models import (
    init_db,
    insert_url,
    increment_visit_count,
    get_url,
    get_all_urls,
    delete_url
)
app = Flask(__name__)

init_db()
def get_short_code(length =6):
    return "".join(random.choice(string.ascii_letters+ string.digits, k= length) )

@app.route('/', methods = ['GET','POST'])
def index():
    if request.method == 'POST':
        original_url = request.form['url']
        short_code = get_short_code()
        insert_url(original_url,short_code)
        return redirect("/")
    
    all_url= get_all_urls()
    return render_template("index.html", all_url= all_url)



@app.route('/about')
def about():
    return "This is about page"

if __name__ == "__main__":
    app.run(debug= True)


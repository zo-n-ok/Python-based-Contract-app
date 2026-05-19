# JONOK
from flask import Flask, render_template, request, redirect, url_for
import json
import os
import uuid
from datetime import datetime

app = Flask(__name__)
DATA_FILE = "contacts.json"

def load_data():
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)
        except json.JSONDecodeError:
            return {}
    return {}

def save_data(contacts):
    with open(DATA_FILE, "w") as file:
        json.dump(contacts, file, indent=4)
# TANJINA
@app.route('/')
def index():
    contacts_dict = load_data()
    search_query = request.args.get('search', '').lower()
    sort_by = request.args.get('sort', 'created_at') 
    
    contacts_list = []
    for cid, info in contacts_dict.items():
        contact_obj = info.copy()
        contact_obj['id'] = cid
        contacts_list.append(contact_obj)

    if search_query:
        contacts_list = [
            c for c in contacts_list 
            if search_query in f"{c['first_name']} {c.get('last_name', '')} {c['phone']} {c.get('email', '')}".lower()
        ]
    
    if sort_by in ['first_name', 'last_name']:
        contacts_list.sort(key=lambda x: x.get(sort_by, '').lower())
    elif sort_by == 'created_at':
        contacts_list.sort(key=lambda x: x.get('created_at', ''), reverse=True)
    
    return render_template('index.html', contacts=contacts_list, current_sort=sort_by)
# Suparna
@app.route('/add', methods=['POST'])
def add():
    first = request.form.get('first_name')
    last = request.form.get('last_name', '')
    phone = request.form.get('phone')
    email = request.form.get('email', '')
    
    contact_id = str(uuid.uuid4())
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    contacts = load_data()
    contacts[contact_id] = {
        "first_name": first,
        "last_name": last,
        "phone": phone,
        "email": email,
        "created_at": timestamp
    }
    save_data(contacts)
    return redirect(url_for('index'))
# Shiropa
@app.route('/edit/<contact_id>')
def edit(contact_id):
    contacts = load_data()
    contact = contacts.get(contact_id)
    if not contact:
        return redirect(url_for('index'))
    return render_template('edit.html', contact=contact, contact_id=contact_id)

@app.route('/update/<contact_id>', methods=['POST'])
def update(contact_id):
    contacts = load_data()
    if contact_id in contacts:
        contacts[contact_id]['first_name'] = request.form.get('first_name')
        contacts[contact_id]['last_name'] = request.form.get('last_name', '')
        contacts[contact_id]['phone'] = request.form.get('phone')
        contacts[contact_id]['email'] = request.form.get('email', '')
        save_data(contacts)
    return redirect(url_for('index'))
# Zinia
@app.route('/delete/<contact_id>')
def delete(contact_id):
    contacts = load_data()
    if contact_id in contacts:
        del contacts[contact_id]
        save_data(contacts)
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)
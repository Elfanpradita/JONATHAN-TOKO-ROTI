from flask import current_app as app
from flask import render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from .models import db, Supplier, Material, Transaction, User

# --- ROUTE AUTHENTICATION ---
@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            return redirect(url_for('dashboard'))
        else:
            flash('Username atau Password salah!')
    
    return render_template('login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

# --- EXISTING ROUTES (PROTECTED) ---

@app.route('/')
@login_required # Hanya bisa diakses jika sudah login
def dashboard():
    low_stock_materials = Material.query.filter(Material.current_stock <= Material.min_stock).all()
    total_materials = Material.query.count()
    total_suppliers = Supplier.query.count()
    return render_template('dashboard.html', low_stock=low_stock_materials, 
                           t_mat=total_materials, t_sup=total_suppliers)

@app.route('/inventory')
@login_required
def inventory():
    materials = Material.query.all()
    return render_template('inventory.html', materials=materials)

@app.route('/add_material', methods=['POST'])
@login_required
def add_material():
    # Code sama seperti sebelumnya
    name = request.form.get('name')
    unit = request.form.get('unit')
    storage = request.form.get('storage')
    min_stock = request.form.get('min_stock')
    
    new_mat = Material(name=name, unit=unit, storage_type=storage, min_stock=min_stock)
    db.session.add(new_mat)
    db.session.commit()
    return redirect(url_for('inventory'))

@app.route('/suppliers')
@login_required
def suppliers():
    suppliers = Supplier.query.all()
    return render_template('suppliers.html', suppliers=suppliers)

@app.route('/transactions', methods=['GET', 'POST'])
@login_required
def transactions():
    # Code sama seperti sebelumnya
    if request.method == 'POST':
        mat_id = request.form.get('material_id')
        trans_type = request.form.get('type')
        qty = float(request.form.get('quantity'))
        sup_id = request.form.get('supplier_id') if request.form.get('supplier_id') else None
        
        material = Material.query.get(mat_id)
        
        if trans_type == 'IN':
            material.current_stock += qty
        elif trans_type in ['OUT', 'WASTE']:
            if material.current_stock >= qty:
                material.current_stock -= qty
            else:
                flash('Stok tidak cukup!')
                return redirect(url_for('transactions'))

        new_trans = Transaction(
            material_id=mat_id,
            type=trans_type,
            quantity=qty,
            supplier_id=sup_id,
            notes=request.form.get('notes')
        )
        db.session.add(new_trans)
        db.session.commit()
        return redirect(url_for('transactions'))

    recents = Transaction.query.order_by(Transaction.date.desc()).limit(10).all()
    materials = Material.query.all()
    suppliers_list = Supplier.query.all()
    return render_template('transactions.html', transactions=recents, materials=materials, suppliers=suppliers_list)
from .models import db, Supplier, User

def seed_data():
    # 1. Seed User
    if not User.query.filter_by(username='zaenal').first():
        manager = User(username='zaenal', role='Manager') # Sesuai PDF Zaenal adalah Manajer Pabrik 
        manager.set_password('admin123') # Password default
        
        staff = User(username='staf', role='Staff') # Staf gudang 
        staff.set_password('staf123')
        
        db.session.add(manager)
        db.session.add(staff)
        db.session.commit()
        print("User Zaenal & Staf created.")

    # 2. Seed Supplier (Code yang lama tetap sama)
    if not Supplier.query.first():
        suppliers = [
            {"code": "SUP001", "name": "PT Zeelandia Indonesia", "addr": "Karawaci", "prod": "Premix (Muffin, Chiffon), Margarine"},
            {"code": "SUP002", "name": "PT. Kabulindo Jaya", "addr": "-", "prod": "Tepung Terigu (Falcon Emas)"},
            {"code": "SUP003", "name": "Toko Aseng", "addr": "Dasana Indah", "prod": "Gula, Terigu, Minyak, Garam"},
            {"code": "SUP004", "name": "Aflah Packaging", "addr": "-", "prod": "Kemasan plastik OPP"},
            {"code": "SUP005", "name": "PT. Madusari Nusaperdan", "addr": "Bekasi", "prod": "Sosis Vigo"},
            {"code": "SUP006", "name": "Oemah Telur", "addr": "-", "prod": "Telur"},
            {"code": "SUP007", "name": "Sarana Boga", "addr": "-", "prod": "Wippy Cream, Choco Chip, Mika"},
            {"code": "SUP008", "name": "Toko Laris", "addr": "-", "prod": "Keju, Selai, Susu, Coklat"}
        ]
        for s in suppliers:
            db.session.add(Supplier(code=s['code'], name=s['name'], address=s['addr'], products_supplied=s['prod']))
        db.session.commit()
        print("Database seeded with PDF Supplier Data.")
import os
import shutil
import sqlite3
import csv

# Define paths
base_dir = r"d:\Vinicius P. Barbosa\Projetos\bike_store"
data_dir = os.path.join(base_dir, "data")
db_path = os.path.join(base_dir, "bike_store.db")
db_in_data = os.path.join(data_dir, "bike_store.db")

print("--- Iniciando a Organização e Ingestão de Dados ---")

# 1. Create data directory if it doesn't exist
if not os.path.exists(data_dir):
    os.makedirs(data_dir)
    print(f"[PASTA] Diretório criado: {data_dir}")

# 2. Move CSV files to data directory if they are in the base directory
csv_files = [
    "brands.csv", "categories.csv", "customers.csv", "products.csv",
    "stores.csv", "staffs.csv", "orders.csv", "order_items.csv", "stocks.csv"
]

for file in csv_files:
    src = os.path.join(base_dir, file)
    dst = os.path.join(data_dir, file)
    if os.path.exists(src):
        shutil.move(src, dst)
        print(f"[MOVIMENTO] {file} -> data/{file}")
    elif os.path.exists(dst):
        print(f"[OK] {file} já está na pasta data/")
    else:
        print(f"[AVISO] Arquivo {file} não foi encontrado na raiz nem na pasta data.")

# 3. Function to build the database schema and populate it
def create_and_populate_db(target_db_path):
    print(f"\n[SQLITE] Criando banco de dados em: {target_db_path}")
    
    # Remove existing db to rebuild fresh
    if os.path.exists(target_db_path):
        try:
            os.remove(target_db_path)
            print(f"[REMOVIDO] Banco antigo removido para reconstrução.")
        except Exception as e:
            print(f"[ERRO] Não foi possível remover banco antigo: {e}")
            
    conn = sqlite3.connect(target_db_path)
    cursor = conn.cursor()
    
    # Ativar suporte a Chaves Estrangeiras no SQLite
    cursor.execute("PRAGMA foreign_keys = ON;")
    
    # Criar tabelas
    cursor.execute("""
    CREATE TABLE brands (
        brand_id INTEGER PRIMARY KEY,
        brand_name TEXT NOT NULL
    );
    """)
    
    cursor.execute("""
    CREATE TABLE categories (
        category_id INTEGER PRIMARY KEY,
        category_name TEXT NOT NULL
    );
    """)
    
    cursor.execute("""
    CREATE TABLE customers (
        customer_id INTEGER PRIMARY KEY,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        phone TEXT,
        email TEXT NOT NULL,
        street TEXT,
        city TEXT,
        state TEXT,
        zip_code TEXT
    );
    """)
    
    cursor.execute("""
    CREATE TABLE products (
        product_id INTEGER PRIMARY KEY,
        product_name TEXT NOT NULL,
        brand_id INTEGER NOT NULL,
        category_id INTEGER NOT NULL,
        model_year INTEGER,
        list_price REAL NOT NULL,
        FOREIGN KEY (brand_id) REFERENCES brands(brand_id),
        FOREIGN KEY (category_id) REFERENCES categories(category_id)
    );
    """)
    
    cursor.execute("""
    CREATE TABLE stores (
        store_id INTEGER PRIMARY KEY,
        store_name TEXT NOT NULL,
        phone TEXT,
        email TEXT,
        street TEXT,
        city TEXT,
        state TEXT,
        zip_code TEXT
    );
    """)
    
    cursor.execute("""
    CREATE TABLE staffs (
        staff_id INTEGER PRIMARY KEY,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        email TEXT NOT NULL UNIQUE,
        phone TEXT,
        active INTEGER NOT NULL,
        store_id INTEGER NOT NULL,
        manager_id INTEGER,
        FOREIGN KEY (store_id) REFERENCES stores(store_id),
        FOREIGN KEY (manager_id) REFERENCES staffs(staff_id)
    );
    """)
    
    cursor.execute("""
    CREATE TABLE orders (
        order_id INTEGER PRIMARY KEY,
        customer_id INTEGER,
        order_status INTEGER NOT NULL,
        order_date TEXT NOT NULL,
        required_date TEXT NOT NULL,
        shipped_date TEXT,
        store_id INTEGER NOT NULL,
        staff_id INTEGER NOT NULL,
        FOREIGN KEY (customer_id) REFERENCES customers(customer_id),
        FOREIGN KEY (store_id) REFERENCES stores(store_id),
        FOREIGN KEY (staff_id) REFERENCES staffs(staff_id)
    );
    """)
    
    cursor.execute("""
    CREATE TABLE order_items (
        order_id INTEGER NOT NULL,
        item_id INTEGER NOT NULL,
        product_id INTEGER NOT NULL,
        quantity INTEGER NOT NULL,
        list_price REAL NOT NULL,
        discount REAL NOT NULL,
        PRIMARY KEY (order_id, item_id),
        FOREIGN KEY (order_id) REFERENCES orders(order_id),
        FOREIGN KEY (product_id) REFERENCES products(product_id)
    );
    """)
    
    cursor.execute("""
    CREATE TABLE stocks (
        store_id INTEGER NOT NULL,
        product_id INTEGER NOT NULL,
        quantity INTEGER NOT NULL,
        PRIMARY KEY (store_id, product_id),
        FOREIGN KEY (store_id) REFERENCES stores(store_id),
        FOREIGN KEY (product_id) REFERENCES products(product_id)
    );
    """)
    
    conn.commit()
    print("[SQLITE] Estrutura das tabelas criada com sucesso.")
    
    # Helper para carregar os CSVs
    def load_csv_to_table(table_name, columns_count):
        csv_path = os.path.join(data_dir, f"{table_name}.csv")
        if not os.path.exists(csv_path):
            print(f"[ERRO] Arquivo {csv_path} não encontrado!")
            return
            
        with open(csv_path, 'r', encoding='utf-8') as f:
            reader = csv.reader(f)
            header = next(reader)  # pular cabeçalho
            
            placeholders = ", ".join(["?"] * columns_count)
            query = f"INSERT INTO {table_name} VALUES ({placeholders})"
            
            rows_to_insert = []
            for row in reader:
                # Converter string "NULL" em tipo None do Python (vira NULL no SQLite)
                processed_row = [None if val == "NULL" or val == "" else val for val in row]
                
                # Tratar inconsistências de colunas menores/maiores
                while len(processed_row) < columns_count:
                    processed_row.append(None)
                processed_row = processed_row[:columns_count]
                
                rows_to_insert.append(processed_row)
                
            cursor.executemany(query, rows_to_insert)
            conn.commit()
            print(f"[POPULADO] Tabela '{table_name}' preenchida com {len(rows_to_insert)} linhas.")

    # Carregar dados em todas as tabelas na ordem de dependência (PK primeiro)
    load_csv_to_table("brands", 2)
    load_csv_to_table("categories", 2)
    load_csv_to_table("customers", 9)
    load_csv_to_table("products", 6)
    load_csv_to_table("stores", 8)
    load_csv_to_table("staffs", 8)
    load_csv_to_table("orders", 8)
    load_csv_to_table("order_items", 6)
    load_csv_to_table("stocks", 3)
    
    conn.close()
    print(f"[SUCESSO] Ingestão finalizada para {target_db_path}!")

# Criar o banco de dados na raiz do projeto
create_and_populate_db(db_path)

# Criar também uma cópia exata do banco de dados na pasta data/ para garantir ambos os acessos
shutil.copy(db_path, db_in_data)
print(f"[CÓPIA] Cópia idêntica criada em: {db_in_data}")

print("\n--- Organização finalizada! Seu ambiente de dados está pronto para uso! ---")

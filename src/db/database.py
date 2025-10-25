import sqlite3

class Database:
    def __init__(self, db_path):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute("CREATE TABLE IF NOT EXISTS funcionarios (id INTEGER PRIMARY KEY AUTOINCREMENT, nome TEXT, cargo TEXT, departamento TEXT, observacoes TEXT, telefone TEXT, email TEXT, cpf TEXT UNIQUE, status TEXT DEFAULT 'pendente')")

    def insert_funcionario(self, data):
        cpf = str(data["cpf"]).strip()
        cur = self.conn.cursor()
        cur.execute("SELECT COUNT(*) FROM funcionarios WHERE cpf = ?", (cpf,))
        if cur.fetchone()[0] > 0:
            return False
        cur.execute("INSERT INTO funcionarios (nome, cargo, departamento, observacoes, telefone, email, cpf) VALUES (?, ?, ?, ?, ?, ?, ?)", (data["nome"], data["cargo"], data["departamento"], data["observacoes"], data["telefone"], data["email"], cpf))
        self.conn.commit()
        return True

    def fetch_pendentes(self):
        cur = self.conn.cursor()
        cur.execute("SELECT * FROM funcionarios WHERE status='pendente'")
        return cur.fetchall()

    def mark_concluido(self, funcionario_id):
        self.conn.execute("UPDATE funcionarios SET status='concluido' WHERE id=?", (funcionario_id,))
        self.conn.commit()

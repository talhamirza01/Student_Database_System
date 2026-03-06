import sqlite3

class DatabaseManager:
    def __init__(self, db_name="student.db"):
        self.db_name = db_name
        self._create_table()

    def _connect(self):
        return sqlite3.connect(self.db_name)

    def _create_table(self):
        with self._connect() as con:
            con.execute("""
                CREATE TABLE IF NOT EXISTS student (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    stdId TEXT,
                    firstName TEXT,
                    lastName TEXT,
                    dob TEXT,
                    age TEXT,
                    gender TEXT,
                    address TEXT,
                    mobile TEXT
                )
            """)

    def insert(self, stdId, firstName, lastName, dob, age, gender, address, mobile):
        with self._connect() as con:
            con.execute(
                "INSERT INTO student VALUES (NULL,?,?,?,?,?,?,?,?)",
                (stdId, firstName, lastName, dob, age, gender, address, mobile)
            )

    def fetch_all(self):
        with self._connect() as con:
            return con.execute("SELECT * FROM student").fetchall()

    def delete(self, record_id):
        with self._connect() as con:
            con.execute("DELETE FROM student WHERE id=?", (record_id,))

    def search(self, stdId="", firstName="", lastName="", dob="",
               age="", gender="", address="", mobile=""):
        with self._connect() as con:
            return con.execute("""
                SELECT * FROM student WHERE
                stdId=? OR firstName=? OR lastName=? OR dob=? OR
                age=? OR gender=? OR address=? OR mobile=?
            """, (stdId, firstName, lastName, dob, age, gender, address, mobile)).fetchall()

    def update(self, record_id, stdId, firstName, lastName, dob, age, gender, address, mobile):
        with self._connect() as con:
            con.execute("""
                UPDATE student SET
                stdId=?, firstName=?, lastName=?, dob=?,
                age=?, gender=?, address=?, mobile=?
                WHERE id=?
            """, (stdId, firstName, lastName, dob, age, gender, address, mobile, record_id))

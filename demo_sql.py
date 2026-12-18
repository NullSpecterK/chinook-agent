import sqlite3
import tempfile
import time
from pathlib import Path

SCHEMA = '''
CREATE TABLE Artist(ArtistId INTEGER PRIMARY KEY, Name TEXT);
CREATE TABLE Album(AlbumId INTEGER PRIMARY KEY, Title TEXT, ArtistId INTEGER);
CREATE TABLE Genre(GenreId INTEGER PRIMARY KEY, Name TEXT);
CREATE TABLE Track(TrackId INTEGER PRIMARY KEY, Name TEXT, AlbumId INTEGER, GenreId INTEGER, UnitPrice REAL);
CREATE TABLE Employee(EmployeeId INTEGER PRIMARY KEY, FirstName TEXT, LastName TEXT);
CREATE TABLE Customer(CustomerId INTEGER PRIMARY KEY, FirstName TEXT, LastName TEXT, Country TEXT, SupportRepId INTEGER);
CREATE TABLE Invoice(InvoiceId INTEGER PRIMARY KEY,CustomerId INTEGER,InvoiceDate TEXT,Total REAL);
CREATE TABLE InvoiceLine(InvoiceLineId INTEGER PRIMARY KEY, InvoiceId INTEGER, TrackId INTEGER, UnitPrice REAL, Quantity INTEGER);
INSERT INTO Artist VALUES(1,'Artista A');
INSERT INTO Album VALUES(1,'Disco A',1);
INSERT INTO Genre VALUES(1,'Pop');
INSERT INTO Track VALUES(1,'Faixa A',1,1,2);
INSERT INTO Employee VALUES(1,'Agente','A');
INSERT INTO Customer VALUES(1,'Cliente','A','Brasil',1);
INSERT INTO Invoice VALUES(1,1,'2026-01-01',4);
INSERT INTO InvoiceLine VALUES(1,1,1,2,2);
'''


def run(query):
    # Uma base nova e isolada para cada consulta de demonstração.
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder) / "demo.sqlite"
        seed = sqlite3.connect(path)
        try:
            seed.executescript(SCHEMA)
        finally:
            seed.close()
        conn = sqlite3.connect(path.as_uri()+"?mode=ro", uri=True, timeout=0.1)
        try:
            conn.execute("PRAGMA query_only=ON")
            conn.setlimit(sqlite3.SQLITE_LIMIT_LENGTH, 16384)
            conn.setlimit(sqlite3.SQLITE_LIMIT_SQL_LENGTH, 4096)
            conn.setlimit(sqlite3.SQLITE_LIMIT_COLUMN, 24)
            allowed = {sqlite3.SQLITE_SELECT, sqlite3.SQLITE_READ}
            functions = {"avg","sum","total","min","max","count","round","like","lower","upper","strftime","date","coalesce"}
            def permit(action, arg, name, database, trigger):
                if action in allowed or (action == sqlite3.SQLITE_FUNCTION and name in functions):
                    return sqlite3.SQLITE_OK
                return sqlite3.SQLITE_DENY
            conn.set_authorizer(permit)
            deadline = time.monotonic()+0.25
            conn.set_progress_handler(lambda: time.monotonic()>deadline, 500)
            return str(conn.execute(query).fetchmany(50))[:8192]
        finally:
            conn.close()


if __name__ == "__main__":
    print(run("SELECT * FROM Artist"))

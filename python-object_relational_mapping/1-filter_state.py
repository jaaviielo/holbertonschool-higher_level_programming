#!/usr/bin/python3
"""Lists all states starting with N from a MySQL database."""

import MySQLdb
import sys

if __name__ == "__main__":
    """Connects to MySQL and retrieves matching states."""
    db = MySQLdb.connect(
        host="localhost",
        port=3306,
        user=sys.argv[1],
        passwd=sys.argv[2],
        db=sys.argv[3]
    )

    cursor = db.cursor()
    cursor.execute(
        "SELECT * FROM states WHERE name LIKE BINARY 'N%' ORDER BY id ASC"
    )

    for row in cursor.fetchall():
        print(row)

    cursor.close()
    db.close()

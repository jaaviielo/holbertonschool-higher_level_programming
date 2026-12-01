#!/usr/bin/python3
"""Safely filter states by name from a MySQL database."""

import MySQLdb
import sys


def filter_states():
    """Display states matching the provided name."""
    db = MySQLdb.connect(
        host="localhost",
        port=3306,
        user=sys.argv[1],
        passwd=sys.argv[2],
        db=sys.argv[3]
    )

    cur = db.cursor()

    cur.execute(
        "SELECT * FROM states WHERE name = %s ORDER BY id ASC",
        (sys.argv[4],)
    )

    for state in cur.fetchall():
        print(state)

    cur.close()
    db.close()


if __name__ == "__main__":
    filter_states()

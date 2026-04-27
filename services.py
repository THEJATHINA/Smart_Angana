from db import get_connection
import pandas as pd
from typing import List, Dict, Any

def register_child(name: str, dob: str, gender: str, parent_phone: str) -> bool:
    conn = get_connection()
    cursor = conn.cursor()
    
    # Check for duplicate
    cursor.execute(
        "SELECT id FROM children WHERE name = ? AND dob = ?",
        (name, dob)
    )
    if cursor.fetchone():
        conn.close()
        return False # Duplicate found
        
    cursor.execute(
        "INSERT INTO children (name, dob, gender, parent_phone) VALUES (?, ?, ?, ?)",
        (name, dob, gender, parent_phone)
    )
    conn.commit()
    conn.close()
    return True

def get_all_children() -> pd.DataFrame:
    conn = get_connection()
    df = pd.read_sql_query("SELECT * FROM children", conn)
    conn.close()
    return df

def get_children_dict() -> List[Dict[str, Any]]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, name, dob FROM children")
    rows = cursor.fetchall()
    conn.close()
    return [{"id": row["id"], "name": row["name"], "dob": row["dob"]} for row in rows]

def add_growth_record(child_id: int, height: float, weight: float, bmi: float, date: str) -> bool:
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO growth_records (child_id, height, weight, bmi, date) VALUES (?, ?, ?, ?, ?)",
            (child_id, height, weight, bmi, date)
        )
        conn.commit()
        return True
    except Exception as e:
        print(f"Error adding growth record: {e}")
        return False
    finally:
        conn.close()

def get_all_growth_records() -> pd.DataFrame:
    conn = get_connection()
    query = """
    SELECT g.id, c.name as child_name, g.height, g.weight, g.bmi, g.date 
    FROM growth_records g
    JOIN children c ON g.child_id = c.id
    ORDER BY g.date DESC
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

def mark_attendance(records: List[tuple]) -> bool:
    # records is list of (child_id, date, status)
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.executemany(
            "INSERT INTO attendance (child_id, date, status) VALUES (?, ?, ?)",
            records
        )
        conn.commit()
        return True
    except Exception as e:
        print(f"Error marking attendance: {e}")
        return False
    finally:
        conn.close()

def get_attendance_records() -> pd.DataFrame:
    conn = get_connection()
    query = """
    SELECT a.id, c.name as child_name, a.date, a.status 
    FROM attendance a
    JOIN children c ON a.child_id = c.id
    ORDER BY a.date DESC
    """
    df = pd.read_sql_query(query, conn)
    conn.close()
    return df

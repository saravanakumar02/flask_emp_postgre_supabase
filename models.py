import psycopg2

POSTGRES_URL = "postgres://postgres.zwhucxufjxkuuegehmua:AN1GJ2Q6inc3QgJo@aws-1-ap-south-1.pooler.supabase.com:6543/postgres?sslmode=require"

def get_conn():
    return psycopg2.connect(POSTGRES_URL)

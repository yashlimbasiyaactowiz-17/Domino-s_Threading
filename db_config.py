import mysql.connector

# Create database connection
def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="actowiz",
        database="dominos"
    )
    return connection


# Create table for store data
def create_store_table(table_name: str, data_rows: list[dict]):
    column_list = []

    # Detect datatype for each column
    for column_name, value in data_rows[0].items():
        if isinstance(value, int):
            data_type = "INT"
        elif isinstance(value, float):
            data_type = "FLOAT"
        elif isinstance(value, bool):
            data_type = "BOOLEAN"
        else:
            data_type = "VARCHAR(255)"

        column_list.append(f"{column_name} {data_type}")

    column_query = ",".join(column_list)

    create_query = f"""
    CREATE TABLE IF NOT EXISTS {table_name} (
        {column_query}
    )
    """

    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute(create_query)
    connection.commit()
    cursor.close()
    connection.close()


# Create table for city urls
def create_city_table(table_name: str, data_rows: list[dict]):
    column_list = []

    for column_name, value in data_rows[0].items():
        if isinstance(value, bool):
            data_type = "BOOLEAN"
        elif isinstance(value, int):
            data_type = "INT"
        elif isinstance(value, float):
            data_type = "FLOAT"
        else:
            data_type = "VARCHAR(255)"

        column_list.append(f"`{column_name}` {data_type}")

    column_query = ",".join(column_list)

    create_query = f"""
    CREATE TABLE IF NOT EXISTS `{table_name}` (
        {column_query}
    )
    """

    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.execute(create_query)
    connection.commit()
    cursor.close()
    connection.close()


# Insert store data into DB
def insert_store_data(table_name: str, data_rows: list[dict]):
    columns = ",".join(list(data_rows[0].keys()))
    values = ",".join(['%s'] * len(data_rows[0].keys()))

    insert_query = f"INSERT IGNORE INTO {table_name} ({columns}) VALUES ({values})"

    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.executemany(insert_query, [tuple(row.values()) for row in data_rows])
    connection.commit()


# Insert city urls into DB
def insert_city_data(table_name: str, data_rows: list[dict]):
    columns = ",".join(f"`{col}`" for col in data_rows[0].keys())
    values = ",".join(["%s"] * len(data_rows[0]))

    insert_query = f"INSERT IGNORE INTO `{table_name}` ({columns}) VALUES ({values})"

    connection = get_db_connection()
    cursor = connection.cursor()
    cursor.executemany(insert_query, [tuple(row.values()) for row in data_rows])
    connection.commit()
    cursor.close()
    connection.close()


# Fetch city urls one by one (generator)
def get_city_urls(table_name: str):
    connection = get_db_connection()
    cursor = connection.cursor(dictionary=True)

    select_query = f"SELECT city_url FROM `{table_name}`"
    cursor.execute(select_query)

    for row in cursor:
        yield row["city_url"]

    cursor.close()
    connection.close()
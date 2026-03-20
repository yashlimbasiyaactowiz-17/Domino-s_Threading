from parser import main_parser, city_parser
from db_config import insert_store_data, create_store_table, create_city_table, insert_city_data


def run_project():
    store_table = "stores_details"
    city_table = "city_urls"

    #  get city urls
    city_data = city_parser()

    #  save city urls in DB
    create_city_table(city_table, city_data)
    insert_city_data(city_table, city_data)

    # parse all store data using city urls
    store_data = main_parser(city_table)

    #  save store data in DB
    create_store_table(store_table, store_data)
    insert_store_data(store_table, store_data)


if __name__ == "__main__":
    run_project()
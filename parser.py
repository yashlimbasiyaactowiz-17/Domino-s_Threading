from lxml import html
import json
import requests
import os
import gzip
import threading
from x_paths import PATHS
from db_config import get_city_urls

# Request headers
request_headers = {
    'user-agent': 'Mozilla/5.0'
}


# Read HTML file and convert to tree
def load_html(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        tree = html.fromstring(f.read())
        return tree


# Extract all city urls
def city_parser():
    city_data_list = []

    response = requests.get('https://www.dominos.co.in/store-location/', headers=request_headers)
    response.encoding = "utf-8"

    tree = html.fromstring(response.text)

    base_url = "https://www.dominos.co.in/store-location"

    city_names = tree.xpath('//ul[@class="citylist-ul"]//a[@class="citylink"]/text()')

    for city in city_names:
        clean_city = city.split('(')[0].strip().lower().replace(" ", "-")
        final_url = f"{base_url}/{clean_city}"

        city_data_list.append({
            "city_url": final_url
        })

    return city_data_list


# Fetch one city data and extract store info
def process_single_city(url, folder, final_store_list, thread_lock):
    try:
        response = requests.get(url, headers=request_headers)
        response.encoding = "utf-8"

        city_name = url.rstrip('/').split('/')[-1]
        file_path = os.path.join(folder, f"{city_name}.html")

        # Save HTML file
        with open(file_path.gzip, "w", encoding="utf-8") as f:
            f.write(response.text)

        tree = html.fromstring(response.text)

        store_blocks = tree.xpath(PATHS["stores_xpath"])

        local_list = []

        for store in store_blocks:
            brand = store.xpath(PATHS["brand_xpath"])
            area = store.xpath(PATHS["area_xpath"])
            full_address = store.xpath(PATHS["full_address_xpath"]).strip()

            # Remove phone part from address
            address = full_address.split("PH.NO.")[0].strip()

            delivery = store.xpath(PATHS["delivery_time_xpath"])
            price = store.xpath(PATHS["cost_xpath"])
            timing = store.xpath(PATHS["timing_xpath"]).strip()
            menu = store.xpath(PATHS["menu_url_xpath"])
            good_for = store.xpath(PATHS["good_for_xpath"])
            contact = store.xpath(PATHS["contact_xpath"])

            store_data = {
                "Brand": brand,
                "Area": area,
                "Address": address,
                "Delivery_time": delivery,
                "Price": price,
                "Time": timing,
                "Good_for": good_for,
                "Contact": contact,
                "Menu_url": menu,
            }

            local_list.append(store_data)

        # Add data safely using lock
        with thread_lock:
            final_store_list.extend(local_list)

    except Exception as e:
        print(f"Request Failed: {url} | {e}")


# Main parser function
def main_parser(city_table_name):
    url_list = list(get_city_urls(city_table_name))

    all_store_data = []

    folder_name = "html_files"
    os.makedirs(folder_name, exist_ok=True)

    lock = threading.Lock()
    batch_size = 10

    # Process in batches using threads
    for i in range(0, len(url_list), batch_size):
        batch = url_list[i:i + batch_size]

        threads = []

        for url in batch:
            thread = threading.Thread(
                target=process_single_city,
                args=(url, folder_name, all_store_data, lock)
            )
            threads.append(thread)
            thread.start()

        for thread in threads:
            thread.join()

    return all_store_data


# Save data into JSON file
def save_json(data):
    with open("BK.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)
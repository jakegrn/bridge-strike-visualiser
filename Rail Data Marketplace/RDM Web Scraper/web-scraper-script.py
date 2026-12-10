from tkinter.font import names

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
from bs4 import BeautifulSoup
import time
import csv

options = Options()

#By default, program will open chrome in the background to search website.
#Below the uncommented code --headless browser will run invisibly

options.add_argument("--headless")

# Running the chrome browser session

driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

#because of driver install, no need to manually setup chrome driver
column_list = ['Description', 'Data creator', 'Data source last updated', 'Update frequency', 'Tags', 'Themes', 'Temporal granularity', 'Date range', 'Location format', 'Geographical coverage', 'Format type']

all_titles = []
all_urls = []
all_descriptions = []
all_publishers = []
all_licenceTypes = []
all_formats = []
all_lastUpdated = []
all_updateFreq = []
all_tags = []
all_themes = []
all_tempGran = []
all_dateRange = []
all_locFormat = []
all_geoCoverage = []

for page in range(1, 19): # from pages 1 to 18, as the website has 18 pages of data products

    pageUrl = f"https://raildata.org.uk/dataProducts?page={page}"
    print(f"Fetching page {page}...")

    driver.get(pageUrl)
    time.sleep(1)

    #Gets url and waits for page to load properly

    soup = BeautifulSoup(driver.page_source, "html.parser")

    # "html.parser" is python default for BeautifulSoup web scraping

    title_elements = soup.select('.mantine-Text-root.mantine-Anchor-root.mantine-12vosly')

    #Selecting title element specific class needed to search through and collect title

    for element in title_elements:
        url_tail = element.get('href')
        url = 'https://raildata.org.uk' + url_tail

        # hardcoded url to skip for some reason
        if url == 'https://raildata.org.uk/dataProduct/P-cdfe8bf7-1b8c-46f3-9843-7733b763fb4f/overview':
            continue
        else:
            all_urls.append(url)
            print(f'\nGetting {url}')
            driver.get(url)
            time.sleep(4)

            soup = BeautifulSoup(driver.page_source, "html.parser")

            title_val = soup.find("h1").text.strip()

            #extracting descriptions, publishers, licence types, formats, dates of last update and update frequency since they all have the same class
            
            # Loading up source overview url
            for label in column_list:
                data_value = get_content_from_label(label)
                        # inefficient way to check if data_value exists, but it works for now

                        if data_value:
                            if label == column_list[0]:
                                desc_val = data_value.text.strip()
                                all_descriptions.append(desc_val)
                            elif label == column_list[1]:
                                pub_val = data_value.text.strip()
                                all_publishers.append(pub_val)
                            elif label == column_list[2]:
                                last_updated_val = data_value.text.strip()
                                all_lastUpdated.append(last_updated_val)
                            elif label == column_list[3]:
                                update_freq_val = data_value.text.strip()
                                all_updateFreq.append(update_freq_val)
                            elif label == column_list[4]:
                                tags_val = data_value.text.strip()
                                all_tags.append(tags_val)
                            elif label == column_list[5]:
                                themes_val = data_value.text.strip()
                                all_themes.append(themes_val)
                            elif label == column_list[6]:
                                temp_val = data_value.text.strip()
                                all_tempGran.append(temp_val)
                            elif label == column_list[7]:
                                date_val = data_value.text.strip()
                                all_dateRange.append(date_val)
                            elif label == column_list[8]:
                                geo_val = data_value.text.strip()
                                all_geoCoverage.append(geo_val)
                            elif label == column_list[9]:
                                format_val = data_value.text.strip()
                                all_formats.append(format_val)
                            else:
                                print('Unexpected error')
                            print(label + ': ' + data_value.text)
                        else:
                            print("No data value found")
                        
                    else:
                        print("No sibling div found")

                else:
                    print("No label div found")

            # special case: extracting licence type and format type since they require different web links and formats than the other data

            licence_page = url.replace("/overview", "/termsAndConditions")
            licence_header = soup.find("h2", string="Licence type")
            licence_val = licence_header.find_next_sibling("div")
            all_licenceTypes.append(licence_val.text.strip())

            # special case: extracting data product name since it is not in the same format as the other data            

            fieldnames = ['Dataset name', 'URL', 'Description', 'Data creator', 'Data source last updated', 'Update frequency', 'Tags', 'Themes', 'Temporal granularity', 'Date range', 'Location format', 'Geographical coverage','Licence type', 'Format type']

            with open("RDM.csv", "w", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                write.writeheader()

                row = {
                    "Data Product Name": title_val if title_val else "N/A",
                    "URL": url,
                    "Description": desc_val if desc_val else "N/A",
                    "Data Creator": pub_val if pub_val else "N/A",
                    "Data Source Last Updated": last_updated_val if last_updated_val else "N/A",
                    "Update Frequency": update_freq_val if update_freq_val else "N/A",
                    "Tags": tags_val if tags_val else "N/A",
                    "Themes": themes_val if themes_val else "N/A",
                    "Temporal Granularity": temp_val if temp_val else "N/A",
                    "Date Range": date_val if date_val else "N/A",
                    "Location Format": geo_val if geo_val else "N/A",
                    "Geographical Coverage": geo_val if geo_val else "N/A",
                    "Licence Type": licence_val.text.strip() if licence_val else "N/A",
                    "Format Type": format_val if format_val else "N/A"
                }

                writer.writerow(row)

            # resetting soup object to the original page to extract format type
            
            driver.get(pageUrl)
            time.sleep(1)

driver.close()

""" all_data = []
all_data.extend([all_titles, all_urls, all_descriptions, all_publishers, all_licenceTypes, all_formats, all_lastUpdated, all_updateFreq, all_tags, all_themes, all_tempGran, all_dateRange, all_locFormat, all_geoCoverage])
print(all_data)

all_lists = []


with open('RDM.csv', 'w', newline='') as file:
    writer = csv.writer(file)

    for i in range(0,len(all_titles)):
        newlist = []
        for j in range(0,len(all_data)):
            newlist.append(all_data[j][i])
        all_lists.extend([newlist])

    writer.writerow(['Dataset name', 'URL', 'Description', 'Data creator', 'Data source last updated', 'Update frequency', 'Tags', 'Themes', 'Temporal granularity', 'Date range', 'Location format', 'Geographical coverage','Licence type', 'Format type'])
    writer.writerows(all_lists)
     """



        
        # Example of element

'''<a class="mantine-Text-root mantine-Anchor-root mantine-12vosly"
        href="/dataProduct/P-b717c75b-7a82-41ad-ac10-ac17467f87cc/overview"
        title="RDG private data file - Future Venues">
        RDG private data file - Future Venues
        <span class="visually-hidden">
        (1 of 205)
        </span>
        </a>
'''

def get_content_from_label(label):
    label_div = soup.find(string=label)
    if label_div:
        parent_col = label_div.find_parent("div")
        sibling_col = parent_col.find_next_sibling("div")
        if sibling_col:
            # keep looking for the next child div until we find one that contains the string
            data_value = sibling_col.find("div")
            if data_value:
                return data_value.text.strip()
    return None

        
##        print(element)
##
##totalSources = len(all_titles)
##
###appends whitespace stripped element to all titles list
##
##for i, title in enumerate(all_titles, 1):
##    print(f"{i}. {title}")



#enumerate essentially indexes all items from tuple or list, second parameter states what starting value to increment from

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
column_list = ['Description', 'Data creator', 'Data source last updated', 'Update frequency', 'Tags', 'Themes', 'Temporal granularity', 'Date range', 'Location format', 'Geographical coverage']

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

for page in range(1, 19):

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
        if url == 'https://raildata.org.uk/dataProduct/P-cdfe8bf7-1b8c-46f3-9843-7733b763fb4f/overview':
            continue
        else:
            all_urls.append(url)
            print(f'\nGetting {url}')
            driver.get(url)
            time.sleep(4)

            soup = BeautifulSoup(driver.page_source, "html.parser")


            #extracting descriptions, publishers, licence types, formats, dates of last update and update frequency since they all have the same class
            
            # Loading up source overview url
            for label in column_list:
                # label_div = soup.find("h3", string=label)
                label_div = soup.find(string=label)
                #printing None
                #validating if column label exists in web page
                
                if label_div:

                    # This heading lives inside a 'parent' div that has the class mantine-Grid-col

                    parent_col = label_div.find_parent("div")
                    #, class_="mantine-Grid-col"
                    
                    # Then we find the 'sibling' (next div that lies underneath another div
                    # of that parent div so that we can extract the text from where the data class is

                    sibling_col = parent_col.find_next_sibling("div")
                    
                    # validating if sibling column exists
                    
                    if sibling_col:
                        data_value = sibling_col.find("div", class_="mantine-Text-root mantine-qhtyrp")
                        
                        if data_value:

                            if label == column_list[0]:
                                all_descriptions.append(data_value.text)
                            elif label == column_list[1]:
                                all_publishers.append(data_value.text)
                            elif label == column_list[2]:
                                all_lastUpdated.append(data_value.text)
                            elif label == column_list[3]:
                                all_updateFreq.append(data_value.text)
                            elif label == column_list[4]:
                                all_tags.append(data_value.text)
                            elif label == column_list[5]:
                                all_themes.append(data_value.text)
                            elif label == column_list[6]:
                                all_tempGran.append(data_value.text)
                            elif label == column_list[7]:
                                all_dateRange.append(data_value.text)
                            elif label == column_list[8]:
                                all_locFormat.append(data_value.text)
                            elif label == column_list[9]:
                                all_geoCoverage.append(data_value.text)
                            else:
                                print('Unexpected error')
                                
                            print(label + ': ' + data_value.text)

                        else:
                            print("No data value found")
                        
                    else:
                        print("No sibling div found")

                else:
                    print("No label div found")

            #extracting licence types

            licence_label = soup.find(class_="mantine-Text-root mantine-qhtyrp", string = "Licence type")
            licence_element = licence_label.find_next_sibling("div")
            all_licenceTypes.append(licence_element.text.strip())
            print("Licence type: " + licence_element.text.strip())

            # extracting formatting types
            
            format_element = soup.find(class_="mantine-h9iq4m mantine-Badge-inner")
            all_formats.append(format_element.text.strip())
            print("Format type: " + format_element.text.strip())

            title_element = soup.find("h1", class_="mantine-Text-root mantine-Title-root mantine-rsfymr")
            title = title_element.text.strip()
            all_titles.append(title)
            
            driver.get(pageUrl)
            time.sleep(1)

driver.close()

all_data = []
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
        
##        print(element)
##
##totalSources = len(all_titles)
##
###appends whitespace stripped element to all titles list
##
##for i, title in enumerate(all_titles, 1):
##    print(f"{i}. {title}")



#enumerate essentially indexes all items from tuple or list, second parameter states what starting value to increment from

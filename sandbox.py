'''
Quick web scraper retreiving Palo Alto Networks hardware end of life dates,
last supported OS versions, and replacement products.
'''

from pprint import pprint
from re import sub
from requests import get
from bs4 import BeautifulSoup

def main():
    '''
    Main function
    '''

    eol = {}
    eol_url = 'https://www.paloaltonetworks.com/services/support/' \
            'end-of-life-announcements/hardware-end-of-life-dates'
    data = get(eol_url, timeout=10).text
    html_page = BeautifulSoup(data, 'html.parser')
    html_table = html_page.find('table')

    for row in html_table.tbody.find_all('tr'):
        columns = row.find_all('td')
        if columns:
            eol_date = columns[2].text.strip()
            last_os = columns[4].text.strip()
            replacement = columns[5].text.strip()
            products = sub(r'\(|\)', '', columns[0].text.strip())
            if '\n' in products or ', ' in products:
                products_list = products.replace('\n', ', ').split(', ')
                for product in products_list:
                    pproduct = product.replace(',', '').strip()
                    eol[product] = {}
                    eol[product]['date'] = eol_date
                    eol[product]['last_os'] = last_os
                    eol[product]['replacement'] = replacement

    pprint(eol)

if __name__ == '__main__':
    main()

import time

import chromedriver_binary
import pandas as pd
from scrapy.selector import Selector
from selenium import webdriver
from selenium.webdriver.chrome.options import Options


class Sama:
    def start(self):
        options = Options()
        options.add_experimental_option("detach", True)
        options.add_argument(
            "user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/96.0.4664.110 Safari/537.36"
        )
        options.add_argument("start-maximized")
        options.add_experimental_option("excludeSwitches", ["enable-automation"])
        options.add_experimental_option("useAutomationExtension", False)
        options.add_argument("--disable-blink-features=AutomationControlled")
        self.driver = webdriver.Chrome(options=options)

    def target_url(self, url):
        self.driver.get(url)
        time.sleep(15)
        self.scrap(url)

    def scrap(self, url):
        html = self.driver.page_source
        resp = Selector(text=html)
        (
            entity_name,
            website_link,
            categories,
            activity_type,
            unified_number,
            commercial_register_number,
            licensing_number,
            license_expiration,
            license_status,
            id_number,
        ) = ("", "", "", "", "", "", "", "", "", "")
        group = ""

        if url == "https://www.sama.gov.sa/en-US/LicenseEntities/Pages/LicensedBanks.aspx":
            group = "Banks"
            data = resp.xpath('//td[@class="footable-first-visible"]/parent::tr')
            for dat in data:
                entity_name = dat.xpath(
                    'normalize-space(.//td[@class="footable-first-visible"]/a/text())'
                ).extract_first()
                if not entity_name:
                    entity_name = dat.xpath(
                        'normalize-space(.//td[@class="footable-first-visible"]/text())'
                    ).extract_first()
                website_link = dat.xpath(
                    'normalize-space(.//td[@class="footable-first-visible"]/a/@href)'
                ).extract_first()
                categories = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][2]/text())'
                ).extract_first()
                activity_type = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][3]/text())'
                ).extract_first()
                unified_number = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][4]/text())'
                ).extract_first()
                commercial_register_number = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][5]/text())'
                ).extract_first()
                self.save(
                    entity_name,
                    website_link,
                    categories,
                    activity_type,
                    unified_number,
                    commercial_register_number,
                    licensing_number,
                    license_expiration,
                    license_status,
                    id_number,
                    group,
                    url,
                )

        elif url == "https://www.sama.gov.sa/en-US/LicenseEntities/Pages/FinanceLicencedEntities.aspx":
            group = "Finance"
            data = resp.xpath('//td[@class="footable-first-visible"]/parent::tr')
            for dat in data:
                entity_name = dat.xpath(
                    'normalize-space(.//td[@class="footable-first-visible"]/a/text())'
                ).extract_first()
                if not entity_name:
                    entity_name = dat.xpath(
                        'normalize-space(.//td[@class="footable-first-visible"]/text())'
                    ).extract_first()
                website_link = dat.xpath(
                    'normalize-space(.//td[@class="footable-first-visible"]/a/@href)'
                ).extract_first()
                categories = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][2]/text())'
                ).extract_first()
                activity_type = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][3]/text())'
                ).extract_first()
                unified_number = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][4]/text())'
                ).extract_first()
                licensing_number = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][5]/text())'
                ).extract_first()
                self.save(
                    entity_name,
                    website_link,
                    categories,
                    activity_type,
                    unified_number,
                    commercial_register_number,
                    licensing_number,
                    license_expiration,
                    license_status,
                    id_number,
                    group,
                    url,
                )

        elif url == "https://www.sama.gov.sa/en-US/LicenseEntities/Pages/Licensed_Companies.aspx":
            group = "Insurance"
            data = resp.xpath('//td[@class="footable-first-visible"]/parent::tr')
            for dat in data:
                entity_name = dat.xpath(
                    'normalize-space(.//td[@class="footable-first-visible"]/a/text())'
                ).extract_first()
                if not entity_name:
                    entity_name = dat.xpath(
                        'normalize-space(.//td[@class="footable-first-visible"]/text())'
                    ).extract_first()
                website_link = dat.xpath(
                    'normalize-space(.//td[@class="footable-first-visible"]/a/@href)'
                ).extract_first()
                categories = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][2]/text())'
                ).extract_first()
                activity_type = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][3]/text())'
                ).extract_first()
                id_number = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][4]/text())'
                ).extract_first()
                licensing_number = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][5]/text())'
                ).extract_first()
                license_expiration = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][6]/text())'
                ).extract_first()
                license_status = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][7]/text())'
                ).extract_first()
                self.save(
                    entity_name,
                    website_link,
                    categories,
                    activity_type,
                    unified_number,
                    commercial_register_number,
                    licensing_number,
                    license_expiration,
                    license_status,
                    id_number,
                    group,
                    url,
                )

        elif url == "https://www.sama.gov.sa/en-US/LicenseEntities/Pages/Licensed_Payment_Service_Providers_companies.aspx":
            group = "Payments"
            data = resp.xpath('//td[@class="footable-first-visible"]/parent::tr')
            for dat in data:
                entity_name = dat.xpath(
                    'normalize-space(.//td[@class="footable-first-visible"]/a/text())'
                ).extract_first()
                if not entity_name:
                    entity_name = dat.xpath(
                        'normalize-space(.//td[@class="footable-first-visible"]/text())'
                    ).extract_first()
                website_link = dat.xpath(
                    'normalize-space(.//td[@class="footable-first-visible"]/a/@href)'
                ).extract_first()
                activity_type = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][2]/text())'
                ).extract_first()
                id_number = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][3]/text())'
                ).extract_first()
                license_expiration = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][4]/text())'
                ).extract_first()
                self.save(
                    entity_name,
                    website_link,
                    categories,
                    activity_type,
                    unified_number,
                    commercial_register_number,
                    licensing_number,
                    license_expiration,
                    license_status,
                    id_number,
                    group,
                    url,
                )

        elif url == "https://www.sama.gov.sa/en-US/LicenseEntities/Pages/Licensed-Money-Exchangers-Centers.aspx":
            group = "Licensed Money Exchange Centers"
            data = resp.xpath('//td[@class="footable-first-visible"]/parent::tr')
            for dat in data:
                entity_name = dat.xpath(
                    'normalize-space(.//td[@class="footable-first-visible"]/a/text())'
                ).extract_first()
                if not entity_name:
                    entity_name = dat.xpath(
                        'normalize-space(.//td[@class="footable-first-visible"]/text())'
                    ).extract_first()
                website_link = dat.xpath(
                    'normalize-space(.//td[@class="footable-first-visible"]/a/@href)'
                ).extract_first()
                activity_type = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][2]/text())'
                ).extract_first()
                unified_number = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][3]/text())'
                ).extract_first()
                licensing_number = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][4]/text())'
                ).extract_first()
                self.save(
                    entity_name,
                    website_link,
                    categories,
                    activity_type,
                    unified_number,
                    commercial_register_number,
                    licensing_number,
                    license_expiration,
                    license_status,
                    id_number,
                    group,
                    url,
                )

        else:
            group = "Credit Information"
            data = resp.xpath('//td[@class="footable-first-visible"]/parent::tr')
            for dat in data:
                entity_name = dat.xpath(
                    'normalize-space(.//td[@class="footable-first-visible"]/a/text())'
                ).extract_first()
                if not entity_name:
                    entity_name = dat.xpath(
                        'normalize-space(.//td[@class="footable-first-visible"]/text())'
                    ).extract_first()
                website_link = dat.xpath(
                    'normalize-space(.//td[@class="footable-first-visible"]/a/@href)'
                ).extract_first()
                activity_type = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][2]/text())'
                ).extract_first()
                unified_number = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][3]/text())'
                ).extract_first()
                licensing_number = dat.xpath(
                    'normalize-space(.//td[@style="display: table-cell;"][4]/text())'
                ).extract_first()
                self.save(
                    entity_name,
                    website_link,
                    categories,
                    activity_type,
                    unified_number,
                    commercial_register_number,
                    licensing_number,
                    license_expiration,
                    license_status,
                    id_number,
                    group,
                    url,
                )

    def save(
        self,
        entity_name,
        website_link,
        categories,
        activity_type,
        unified_number,
        commercial_register_number,
        licensing_number,
        license_expiration,
        license_status,
        id_number,
        group,
        url,
    ):
        print()
        print("entity_name", entity_name)
        print("website_link", website_link)
        print("Categories", categories)
        print("Activity_Type", activity_type)
        print("Unified_Number", unified_number)
        print("Commercial_Register_Number", commercial_register_number)
        print("Licensing_Number", licensing_number)
        print("License_Expiration", license_expiration)
        print("License_Status", license_status)
        print("ID_Number", id_number)
        print("group", group)
        print("url", url)
        print()

        data = {
            "Entity name/Company Name": [entity_name],
            "Website link": [website_link],
            "Categories": [categories],
            "Activity Type": [activity_type],
            "Unified Number": [unified_number],
            "Commercial Register Number": [commercial_register_number],
            "Licensing Number": [licensing_number],
            "License Expiration": [license_expiration],
            "License Status": [license_status],
            "ID Number": [id_number],
            "Group": [group],
            "Scraped Url": [url],
        }

        current_df = pd.DataFrame(data)

        try:
            existing_df = pd.read_excel("sama_company_data.xlsx")
            updated_df = pd.concat([existing_df, current_df], ignore_index=True)
        except FileNotFoundError:
            updated_df = current_df

        updated_df.to_excel("sama_company_data.xlsx", index=False)


if __name__ == "__main__":
    scraper = Sama()
    scraper.start()
    urls = [
        "https://www.sama.gov.sa/en-US/LicenseEntities/Pages/LicensedBanks.aspx",
        "https://www.sama.gov.sa/en-US/LicenseEntities/Pages/FinanceLicencedEntities.aspx",
        "https://www.sama.gov.sa/en-US/LicenseEntities/Pages/Licensed_Companies.aspx",
        "https://www.sama.gov.sa/en-US/LicenseEntities/Pages/Licensed_Payment_Service_Providers_companies.aspx",
        "https://www.sama.gov.sa/en-US/LicenseEntities/Pages/Licensed-Money-Exchangers-Centers.aspx",
        "https://www.sama.gov.sa/en-US/LicenseEntities/Pages/CreditBureaus.aspx",
    ]
    for url in urls:
        scraper.target_url(url)

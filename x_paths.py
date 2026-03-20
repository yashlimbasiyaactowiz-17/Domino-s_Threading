# All xpath paths used in parsing
PATHS = {
    "stores_xpath": '//div[contains(@class,"panel panel-default custom-panel")]',
    "brand_xpath": 'string(.//div[@class="media-body"]//h2/text())',
    "area_xpath": 'string(.//div[@class="media-body"]//p/text())',
    "full_address_xpath": 'string(.//div[@class="media-body"]/p[@class="grey-text mb-0"])',
    "delivery_time_xpath": 'string(.//div[@class="media-body"]/p[@class="red-text mb-0"]/text())',
    "cost_xpath": 'string(.//span[@class="col-xs-9 col-md-9 pl0"]/text())',
    "timing_xpath": 'string(.//div[@class="col-xs-9 col-md-9 pl0 search-grid-right-text"]/text())',
    "menu_url_xpath": 'string(.//a[contains(text(),"View Menu")]/@href)',
    "good_for_xpath": 'string(.//p[@class="mb-0"]/text())',
    "contact_xpath": 'string(.//div[@class="modal-body text-center"]/p[@class="fontsize2 bold zred"]/text())',
}
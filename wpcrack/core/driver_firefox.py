from wpcrack.core.core import get_proxy_browser, get_mode
from selenium import webdriver
from selenium.webdriver.firefox.options import Options

def driver_firefox():
    proxy = get_proxy_browser()
    headless = get_mode()
    
    options = Options()

    if headless:
        options.add_argument("--headless")
    
    if proxy:
        PROXY_HOST = proxy["host"]
        PROXY_PORT = int(proxy["port"])
        
        options.set_preference("network.proxy.type", 1)
        options.set_preference("network.proxy.socks", PROXY_HOST)
        options.set_preference("network.proxy.socks_port", PROXY_PORT)
        options.set_preference("network.proxy.socks_version", 5)
        options.set_preference("network.proxy.socks_remote_dns", True)
    
    options.set_preference("dom.webdriver.enabled", False)
    options.set_preference("useAutomationExtension", False)

    options.set_preference("media.peerconnection.enabled", False)
    options.set_preference("intl.accept_languages", "en-US, en")
    options.set_preference("toolkit.telemetry.enabled", False)
    options.set_preference("datareporting.healthreport.uploadEnabled", False)

    options.set_preference("permissions.default.image", 2)
    #options.set_preference("browser.display.use_document_fonts", 0)
    options.set_preference("media.autoplay.default", 5)

    
    options.add_argument("--private")
    
    driver = webdriver.Firefox(options=options)

    return driver

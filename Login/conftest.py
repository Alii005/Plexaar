from selenium import webdriver
from selenium.webdriver.chrome.service import Service
import pytest

driver = None


def pytest_addoption(parser):
    parser.addoption(
        "--browser_name", action="store", default="chrome"
    )


@pytest.fixture(scope="class")
def setup(request):
    global driver
    browser_name = request.config.getoption("browser_name")
    if browser_name == "chrome":
        driver_service = Service(executable_path="C:\\chromedriver.exe")
        driver = webdriver.Chrome(service=driver_service)
        driver.maximize_window()
    elif browser_name == "firefox":
        driver = webdriver.Firefox(executable_path="C:\\geckodriver.exe")

    driver.get("https://calendex-preprod.plexaar.com/")
    request.cls.driver = driver
    yield
    driver.quit()


@pytest.mark.hookwrapper
def pytest_runtest_makereport(item):
    """
    Capture screenshot on test failure and embed in HTML report (if pytest-html is installed).
    """
    outcome = yield
    report = outcome.get_result()
    extra = getattr(report, 'extra', [])

    pytest_html = item.config.pluginmanager.getplugin('html')
    if pytest_html is None:
        # If pytest-html is not installed, just return without error
        return

    if report.when in ("call", "setup"):
        xfail = hasattr(report, "wasxfail")
        if (report.skipped and xfail) or (report.failed and not xfail):
            file_name = report.nodeid.replace("::", "_") + ".png"
            _capture_screenshot(file_name)
            if file_name:
                html = (
                    '<div><img src="%s" alt="screenshot" style="width:304px;height:228px;" '
                    'onclick="window.open(this.src)" align="right"/></div>'
                ) % file_name
                extra.append(pytest_html.extras.html(html))
        report.extra = extra


def _capture_screenshot(name):
    if driver:
        driver.get_screenshot_as_file(name)

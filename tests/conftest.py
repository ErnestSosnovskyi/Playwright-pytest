import pytest
import allure

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    
    if report.when in ["setup", "call"] and report.failed:
        page = item.funcargs.get("page")
        if page:
            try:
                if not page.is_closed():
                    screenshot = page.screenshot(full_page=True, timeout=5000)
                    allure.attach(
                        screenshot,
                        name=f"Screenshot_{item.name}",
                        attachment_type=allure.attachment_type.PNG
                    )
            except Exception as e:
                print(f"\n[Warning] Failed to take screenshot for {item.name}: {e}")
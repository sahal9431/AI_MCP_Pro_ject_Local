from playwright.sync_api import sync_playwright
import re


def test_signin():
    url = "https://rahulshettyacademy.com/loginpagePractise/"
    with sync_playwright() as p:
        # Launch a visible browser so the UI opens during the test (set slow_mo to slow down actions)
        browser = p.chromium.launch(headless=False, slow_mo=150)
        context = browser.new_context()
        page = context.new_page()
        page.goto(url, wait_until="domcontentloaded")

        # Fill username/password (multiple selector fallbacks)
        page.wait_for_selector('input#username, input[name="username"], input[type="text"]', timeout=5000)
        page.fill('input#username, input[name="username"], input[type="text"]', 'rahulshettyacademy')
        page.fill('input#password, input[name="password"], input[type="password"]', 'learning')

        # If the page requires choosing a user type (radio), click the first radio option
        try:
            first_radio = page.query_selector('input[type="radio"]')
            if first_radio:
                first_radio.click()
        except Exception:
            pass

        # Click sign-in (try several selectors)
        signed_in = False
        for sel in ['.signInBtn', 'button:has-text("Sign In")', 'input[type="submit"]', 'button[type="submit"]']:
            try:
                page.click(sel, timeout=3000)
                signed_in = True
                break
            except Exception:
                continue

        # If a modal appears (OK/Okay), accept it and continue
        try:
            ok_selector = 'button:has-text("OK"), button:has-text("Okay"), .modal-footer button'
            if page.locator(ok_selector).count() > 0:
                page.click(ok_selector)
        except Exception:
            pass

        # Give the page time to navigate or update
        try:
            page.wait_for_url(re.compile(r".*(courses|dashboard|shop|inventory|home).*"), timeout=7000)
            success = True
        except Exception:
            success = page.url != url

        assert signed_in, "Failed to click sign-in button"
        assert success, f"Sign-in did not appear to succeed (still on {url})"

        context.close()
        browser.close()

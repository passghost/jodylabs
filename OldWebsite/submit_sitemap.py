#!/usr/bin/env python3
"""
Submit sitemap to Google Search Console using browser automation
Note: Requires playwright to be installed: pip install playwright && playwright install chromium
"""
try:
    from playwright.sync_api import sync_playwright
except ImportError:
    print("Playwright not installed. Please use the manual method instead:")
    print("1. Go to: https://search.google.com/search-console/sitemaps?resource=https://passghost.github.io/jodylabs/")
    print("2. Add sitemap: sitemap.xml")
    print("3. Click Submit")
    exit(1)

import time

SITE_URL = 'https://passghost.github.io/jodylabs/'
SITEMAP_URL = f'{SITE_URL}sitemap.xml'

def submit_sitemap():
    """Submit sitemap using browser automation"""
    print('=== Google Search Console Sitemap Submission ===\n')
    print(f'Site: {SITE_URL}')
    print(f'Sitemap: {SITEMAP_URL}\n')
    
    with sync_playwright() as p:
        # Launch browser
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()
        
        try:
            # Go to Search Console
            print('Opening Search Console...')
            page.goto('https://search.google.com/search-console')
            
            # Wait for page to load
            page.wait_for_load_state('networkidle')
            time.sleep(2)
            
            # Check if logged in
            print('\nPlease log in to your Google account if prompted.')
            print('Waiting for login...')
            
            # Wait for user to log in (this could take a while)
            try:
                page.wait_for_url('**/search-console/**', timeout=300000)  # 5 minute timeout
            except:
                print('Login timeout - please try again')
                return
            
            time.sleep(2)
            
            # Navigate to sitemaps section
            print('\nNavigating to Sitemaps...')
            page.goto(f'https://search.google.com/search-console/sitemaps?resource={SITE_URL}')
            page.wait_for_load_state('networkidle')
            time.sleep(2)
            
            # Look for "Add a new sitemap" button or input
            print('Looking for sitemap submission interface...')
            
            # Try to find the input field
            try:
                # Look for input field
                input_field = page.locator('input[type="text"]').first
                if input_field.is_visible():
                    print('Found sitemap input field')
                    input_field.fill('sitemap.xml')
                    
                    # Look for submit button
                    submit_button = page.locator('button:has-text("Submit")').first
                    if submit_button.is_visible():
                        print('Found submit button')
                        submit_button.click()
                        time.sleep(2)
                        print('✓ Sitemap submitted successfully!')
                    else:
                        print('Could not find submit button')
                else:
                    print('Could not find input field')
                    
            except Exception as e:
                print(f'Error during submission: {e}')
                print('\nPlease submit the sitemap manually:')
                print(f'1. Go to: https://search.google.com/search-console/sitemaps?resource={SITE_URL}')
                print(f'2. Enter: sitemap.xml')
                print(f'3. Click Submit')
            
            print('\nDone!')
            
        except Exception as e:
            print(f'Error: {e}')
        finally:
            browser.close()

if __name__ == '__main__':
    submit_sitemap()
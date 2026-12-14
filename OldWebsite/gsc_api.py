#!/usr/bin/env python3
"""
Google Search Console API helper for JodyLabs
"""
import os
import json
import pickle
from google_auth_oauthlib.flow import Flow
import googleapiclient.discovery
import google.auth.transport.requests

# OAuth2 scope for Search Console
SCOPES = ['https://www.googleapis.com/auth/webmasters']

# Your credentials
CLIENT_ID = '406531131297-vamvnsp5tpqg9f4jn0m8p394r330mmn6.apps.googleusercontent.com'
CLIENT_SECRET = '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'
TOKEN_FILE = 'gsc_token.pickle'

# Your site
SITE_URL = 'https://passghost.github.io/jodylabs/'


def get_credentials():
    """Get OAuth2 credentials"""
    creds = None
    
    # Try to load existing token
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, 'rb') as token:
            creds = pickle.load(token)
        print(f'Loaded existing token from {TOKEN_FILE}')
    
    # If no valid credentials, get new ones
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print('Refreshing expired token...')
            creds.refresh(google.auth.transport.requests.Request())
        else:
            print('No valid credentials found. Starting OAuth flow...')
            flow = Flow.from_client_config(
                {
                    'installed': {
                        'client_id': CLIENT_ID,
                        'client_secret': CLIENT_SECRET,
                        'auth_uri': 'https://accounts.google.com/o/oauth2/auth',
                        'token_uri': 'https://oauth2.googleapis.com/token',
                        'redirect_uris': ['http://localhost']
                    }
                },
                scopes=SCOPES
            )
            
            auth_url, _ = flow.authorization_url(prompt='consent', access_type='offline')
            print(f'\n{"="*60}')
            print('Please visit this URL to authorize the application:')
            print(f'\n{auth_url}\n')
            print('After authorizing, you will be redirected to localhost.')
            print('Copy the "code" parameter from the URL and paste it below.\n{"="*60}\n')
            
            code = input('Enter authorization code: ').strip()
            flow.fetch_token(code=code)
            creds = flow.credentials
            
            # Save token
            with open(TOKEN_FILE, 'wb') as token:
                pickle.dump(creds, token)
            print(f'Token saved to {TOKEN_FILE}')
    
    return creds


def main():
    """Main function"""
    creds = get_credentials()
    
    # Build the Search Console service
    service = googleapiclient.discovery.build(
        'webmasters', 'v3', credentials=creds
    )
    
    print(f'\n=== Google Search Console API ===\n')
    print(f'Site: {SITE_URL}\n')
    
    # List available actions
    print('Available actions:')
    print('1. Submit sitemap')
    print('2. Check sitemap status')
    print('3. Submit URL for indexing')
    print('4. List all sitemaps')
    
    choice = input('\nChoose an action (1-4): ').strip()
    
    if choice == '1':
        # Submit sitemap
        sitemap_url = f'{SITE_URL}sitemap.xml'
        print(f'\nSubmitting sitemap: {sitemap_url}')
        service.sitemaps().submit(siteUrl=SITE_URL, sitemap=sitemap_url).execute()
        print('✓ Sitemap submitted successfully!')
        
    elif choice == '2':
        # Check sitemap status
        print('\nFetching sitemap status...')
        try:
            response = service.sitemaps().list(siteUrl=SITE_URL).execute()
            sitemaps = response.get('sitemap', [])
            if sitemaps:
                for sitemap in sitemaps:
                    print(f"\nSitemap: {sitemap['path']}")
                    print(f"  Errors: {sitemap.get('errors', '0')}")
                    print(f"  Warnings: {sitemap.get('warnings', '0')}")
                    print(f"  Submitted: {sitemap.get('lastSubmitted', 'N/A')}")
                    print(f"  Contents: {sitemap.get('contents', [{}])[0].get('type', 'N/A')}")
            else:
                print('No sitemaps found.')
        except Exception as e:
            print(f'Error: {e}')
            
    elif choice == '3':
        # Submit URL for indexing
        url_to_inspect = input('\nEnter URL to inspect: ').strip() or SITE_URL
        print(f'\nRequesting indexing for: {url_to_inspect}')
        try:
            service.urlInspection().index().inspect(
                body={
                    'inspectionUrl': url_to_inspect,
                    'siteUrl': SITE_URL
                }
            ).execute()
            print('✓ URL submitted for indexing!')
        except Exception as e:
            print(f'Note: URL inspection API may require additional setup. Error: {e}')
            
    elif choice == '4':
        # List all sitemaps
        print('\nListing all sitemaps...')
        try:
            response = service.sitemaps().list(siteUrl=SITE_URL).execute()
            sitemaps = response.get('sitemap', [])
            if sitemaps:
                for i, sitemap in enumerate(sitemaps, 1):
                    print(f"\n{i}. {sitemap['path']}")
                    print(f"   Errors: {sitemap.get('errors', '0')}")
                    print(f"   Warnings: {sitemap.get('warnings', '0')}")
            else:
                print('No sitemaps found.')
        except Exception as e:
            print(f'Error: {e}')


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\n\nCancelled.')
    except Exception as e:
        print(f'\nError: {e}')
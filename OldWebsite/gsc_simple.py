#!/usr/bin/env python3
"""
Simple Google Search Console API script for JodyLabs
"""
import os
import pickle
from google_auth_oauthlib.flow import Flow
import googleapiclient.discovery

# OAuth2 scope for Search Console
SCOPES = ['https://www.googleapis.com/auth/webmasters']

# Your credentials
CLIENT_ID = '406531131297-vamvnsp5tpqg9f4jn0m8p394r330mmn6.apps.googleusercontent.com'
CLIENT_SECRET = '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'
TOKEN_FILE = 'gsc_token.pickle'

# Your site
SITE_URL = 'https://passghost.github.io/jodylabs/'


def get_auth_url():
    """Generate OAuth authorization URL"""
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
    return auth_url


def get_credentials_from_code(code):
    """Exchange authorization code for credentials"""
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
    
    flow.fetch_token(code=code)
    creds = flow.credentials
    
    # Save token
    with open(TOKEN_FILE, 'wb') as token:
        pickle.dump(creds, token)
    print(f'✓ Token saved to {TOKEN_FILE}')
    
    return creds


def load_credentials():
    """Load existing credentials"""
    if os.path.exists(TOKEN_FILE):
        with open(TOKEN_FILE, 'rb') as token:
            creds = pickle.load(token)
        print(f'✓ Loaded token from {TOKEN_FILE}')
        return creds
    return None


def main():
    """Main function"""
    print('\n=== Google Search Console API Helper ===\n')
    
    # Try to load existing credentials
    creds = load_credentials()
    
    if not creds:
        print('\nNo saved credentials found.\n')
        auth_url = get_auth_url()
        print('=' * 80)
        print('STEP 1: Visit this URL in your browser:')
        print(f'\n{auth_url}\n')
        print('=' * 80)
        print('\nSTEP 2: After authorizing, you will be redirected to a localhost URL.')
        print('The URL will look like: http://localhost/?code=4/0Ade_...&scope=...')
        print('\nSTEP 3: Copy the "code" parameter value from that URL (everything after "code=" and before "&")')
        print('\n' + '=' * 80)
        
        code = input('\nEnter the authorization code: ').strip()
        
        try:
            creds = get_credentials_from_code(code)
            print('\n✓ Authentication successful!\n')
        except Exception as e:
            print(f'\n✗ Authentication failed: {e}')
            return
    
    # Build the Search Console service
    service = googleapiclient.discovery.build(
        'webmasters', 'v3', credentials=creds
    )
    
    print(f'\nSite: {SITE_URL}\n')
    print('Available actions:')
    print('1. Submit sitemap')
    print('2. Check sitemap status')
    print('3. List all sitemaps')
    
    choice = input('\nChoose an action (1-3): ').strip()
    
    if choice == '1':
        # Submit sitemap
        sitemap_url = f'{SITE_URL}sitemap.xml'
        print(f'\nSubmitting sitemap: {sitemap_url}')
        try:
            service.sitemaps().submit(siteUrl=SITE_URL, sitemap=sitemap_url).execute()
            print('✓ Sitemap submitted successfully!')
        except Exception as e:
            print(f'✗ Error submitting sitemap: {e}')
            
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
                    contents = sitemap.get('contents', [{}])
                    if contents:
                        print(f"  Type: {contents[0].get('type', 'N/A')}")
            else:
                print('No sitemaps found.')
        except Exception as e:
            print(f'✗ Error: {e}')
            
    elif choice == '3':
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
            print(f'✗ Error: {e}')


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print('\n\nCancelled.')
    except Exception as e:
        print(f'\n✗ Error: {e}')
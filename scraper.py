import pandas as pd
from config import Config

class SHLScraper:
    def __init__(self):
        self.assessments = []

    def load_from_excel(self):
        '''Load assessment data from the Excel file'''
        try:
            # Read the Excel file
            df = pd.read_excel(Config.DATASET_FILE)
            
            print(f"📊 Loaded {len(df)} assessments from Excel")
            print(f"📋 Columns: {', '.join(df.columns.tolist())}")
            
            # Save as CSV for easy processing
            df.to_csv(Config.ASSESSMENTS_FILE, index=False)
            print(f"✅ Data saved to {Config.ASSESSMENTS_FILE}")
            
            return df
            
        except FileNotFoundError:
            print("❌ Excel file not found!")
            print(f"Looking for: {Config.DATASET_FILE}")
            return None
        except Exception as e:
            print(f"❌ Error loading data: {e}")
            return None

    def create_sample_data(self):
        '''Create minimal sample data for testing'''
        sample_data = [
            {
                'assessment_name': 'Verify Interactive - G+',
                'url': 'https://www.shl.com/solutions/products/verify-g-plus/',
                'description': 'Measures general cognitive ability',
                'test_type': 'Cognitive',
                'category': 'Aptitude',
                'skills': 'Problem solving, logical reasoning, numerical ability'
            },
            {
                'assessment_name': 'OPQ (Occupational Personality Questionnaire)',
                'url': 'https://www.shl.com/solutions/products/opq/',
                'description': 'Measures personality characteristics',
                'test_type': 'Personality',
                'category': 'Behavioral',
                'skills': 'Teamwork, leadership, communication'
            }
        ]

        df = pd.DataFrame(sample_data)
        df.to_csv(Config.ASSESSMENTS_FILE, index=False)
        print(f'✅ Sample data created: {len(df)} assessments')
        return df

if __name__ == '__main__':
    scraper = SHLScraper()
    
    # Try to load from Excel first
    df = scraper.load_from_excel()
    
    # If Excel doesn't exist, create sample data
    if df is None:
        print("\n⚠️  Excel file not found. Creating sample data instead...")
        df = scraper.create_sample_data()
    
    print(f"\n📊 Final dataset: {len(df)} assessments")
    if len(df) > 0:
        print("\n📝 First assessment:")
        print(df.iloc[0])

import requests
import pandas as pd

def fetch_job_data(api_url, params):
    """Fetch job data from the Adzuna API."""
    response = requests.get(api_url, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        raise Exception(f"Error fetching data: {response.status_code}")

def process_job_data(job_data):
    """Process the job data and convert it to a DataFrame."""
    jobs = job_data.get('results', [])
    df = pd.DataFrame(jobs)
    return df

def save_to_csv(df, filename):
    """Save the DataFrame to a CSV file."""
    df.to_csv(filename, index=False)

def main():
    api_url = "https://api.adzuna.com/v1/jobs"
    params = {
        'app_id': 'YOUR_APP_ID',
        'app_key': 'YOUR_APP_KEY',
        'results_per_page': 50,
        'location': 'Ahmedabad',
        'category': 'it',
        'salary_min': 0,
        'salary_max': 1000000,
    }
    
    try:
        job_data = fetch_job_data(api_url, params)
        df = process_job_data(job_data)
        save_to_csv(df, "Ahmedabad_Latest.csv")
        print("Job data saved to Ahmedabad_Latest.csv")
    except Exception as e:
        print(e)

if __name__ == "__main__":
    main()
# Job Tracker App

## Overview
The Job Tracker App is a Streamlit application designed to visualize job market data specifically for the Ahmedabad data science job market. It provides insights into job listings, including key performance indicators (KPIs) and visualizations based on user-selected filters.

## Files
- **app.py**: The main Streamlit application that visualizes job market data.
- **job_tracker.py**: Contains the logic for fetching or processing job data, including functions to interact with the Adzuna API or generate the CSV file used in `app.py`.
- **requirements.txt**: Lists the dependencies required for the project.

## Setup Instructions
1. Clone the repository to your local machine:
   ```
   git clone <repository-url>
   cd job-tracker-app
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run the job tracker script to generate the CSV file:
   ```
   python job_tracker.py
   ```

4. Start the Streamlit application:
   ```
   streamlit run app.py
   ```

## Usage
- Open the Streamlit application in your web browser.
- Use the sidebar to filter job listings by seniority level.
- View key metrics such as total jobs, average salary, and top companies.
- Explore visualizations of job data and raw job listings.

## License
This project is licensed under the MIT License.
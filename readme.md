# Crash Data Analysis
## Tasks
- [✅] Download the initial project files from the LMS
- [✅] Write your first commit adding these files in your repository
- [✅] Inspect the code in `main.py`
-[✅] Fill in missing sections of `readme.md`
  - [✅] Fill in *Initial Program Behaviour* section
  - [✅] Fill in the *Future Development* sections
- [✅] Commit the changes to `readme.md` and push the changes to your eng-git repository

## Initial Program Behavior
Fill in this section outlining what the program does.
Focus on:
- What the form of the initial data is 

The initial data is a CSV file, 
which is structured in a table format with various columns representing 
different attributes of crash incidents, such as the year, 
speed limit, crash severity, and other related details.

- The meaning of user inputs and program outputs from the program user's perspective

input: firstly, the program will reminder that user input year (year of accident data) and speed limit. 
And then users provide the year and speed limit and request a Crash Severity Report.  
The program will filter the dataset according to the user-provide year and speed limit, 
only keep eligible crash incident record. It groups these record by severity level, 
such as Fatal Crash, Minor Crash, Non-Injury Crash, Serious Crash.

Output: The program will calculate and display the number of accidents categorized by severity.
For example, if the user inputs:
my input is:
Year: 2024
Seed Limit: 70
output is:
Fatal Crash: 2
Minor Crash: 90
Non-Injury Crash: 34
Serious Crash: 19

## Dependencies
Fill in this section, list any libraries that this program requires to run.
- Data (Waka Kotahi) CC BY 4.0
- [Pandas](https://pandas.pydata.org/)

## How to Run
To execute this program run following command from a terminal:

`pip3 install pandas`

`python3 main.py`

## Future Development
Feature 1: Verify the Validity of User Input

This feature ensures that the user enters a valid year and speed limit. 
When the user inputs an invalid value, the program will give a clear error message, 
prompting the user to correct. Input validation of year and speed limits 
can be implemented using if statements (GeeksforGeeks, n.d). For example, 
When you input an invalid year, "Please enter a valid year (2000-2025)" is displayed. 
Similarly, when the speed limit is out of range, 
"Please enter a valid speed limit (0-110 km/h)" is displayed. 
This feature ensures that only meaningful data is processed, 
thereby improving the quality of the analysis.

Feature 2: Check for Matching Records in the Dataset
When the user enters a valid value, the program cannot find the corresponding record. 
This feature will display a warning message such as "No data is available for the year 
and speed limit entered." Please check the input or select other years and provide 
the years available in the dataset to help users find valid data points, 
in order to enhance the user experience, and ensure that errors do not occur due to missing records.

Feature 3: Allow Filtering by Multiple Factors
This feature helps users find data on accident severity based on various conditions, 
such as location, weather conditions, or time of day. By applying multiple filters, 
users can obtain more granular insights into accident patterns,
helping them make detailed analyses of how different factors contribute to accident severity.

Feature 4: Predictive Modelling for Accident Trends
To improve decision-making, this feature will use machine learning models, 
like decision trees (Aunalytics, n.d.), to predict future accident trends based on historical data. 
For example, governments can use these predictions to allocate ambulance resources efficiently 
and implement safety measures in accident-prone areas, thereby improving public safety.

### Student Lead Features
You are to provide a set of features research and developed by you. They need to integrate the use of libraries **not** presented in the course.

Add the new dataset:This dataset provides the count of people who usually live and are present in New Zealand at the time of the census. It includes population data by region, year, and age group. The data is used to calculate crash rates per 1,000 people, allowing fair comparisons across regions and time.

Plotly libiries: build interactive and animated stacked bar charts. These visualizations display crash severity rates by region and year, allowing users to explore trends over time. Its interactive features, such as tooltips, animation sliders, and color-coded severity levels, which make the data more engaging, insightful, and easier to interpret.

Pandas libiries:was essential for handling the data.
-Load and read CSV files.
-Clean and format the data (e.g handling missing values, filtering age groups),
-Merge crash data with population statistics.
-Group and aggregate data for meaningful analysis.

To support this project, I designed and implemented three functions that 
enhance both analytical accuracy and code reusability:

a3graph_organise() – Data Preparation
This function merges crash records with census population data by year and region. It filters for total population, renames mismatched columns, and calculates the crash rate per 1,000 people, that a key metric that ensures meaningful comparisons between large and small regions.

cleanse_data() – Data Cleaning
This function ensures data quality by:
Replacing invalid values (e.g., "None", "", "null", inf) with NaN,
Removing incomplete records using dropna().
This step improves the reliability and accuracy of all downstream visualizations and analysis.

a3graph() – Visualization:
This function creates an interactive and animated stacked bar chart using Plotly.
The x-axis shows region,
The y-axis represents crash severity per 1,000 people,
The bars are segmented by severity level,
An animation slider allows users to observe changes across 2001, 2006, and 2013.
This visualization offers a clear and dynamic view of how road safety varies across regions and over time.

key trends for Visualization:
-Regions like Otago, Southland, and West Coast had higher total crash rates and a higher share of severe and fatal crashes
-Non-injury crashes most common every regions.
-Auckland have the highest overall crash rates per 1,000 people in 2006, they tend to have a lower proportion of fatal and serious crashes, 
with Most incidents being non-injury or minor crashes.
-Overall decline in severity rates across the three census years: 2001, 2006, and 2013.
-This visualisation has helped reveal regional differences in road safety and temporal trends over the years 


For example you could:

- develop a traffic dashboard using libraries like [streamlit](https://pypi.org/project/streamlit/), [panel](https://pypi.org/project/panel/) or [dash](https://dash.plotly.com/)
- generate Choropleths using [plotly](https://plotly.com/python/choropleth-maps/) that display geographic information on a map
- Application Programming Interface (API) using [requests](https://pypi.org/project/requests/) to integrate live data into your program.

## Citations

As you develop your project you will use a variety of resources. Cite and reference each as using the APA 7th format.
- Aunalytics. (n.d.). Decision trees: An overview. Aunalytics. https://www.aunalytics.com/decision-trees-an-overview/
- GeeksforGeeks. (n.d.). Input validation in Python. GeeksforGeeks. https://www.geeksforgeeks.org/input-validation-in-python/
- Waka Kotahi. _Crash Analysis System (CAS) data_ [Review of  Crash Analysis System (CAS) data]. Retrieved January 13, 2025, from https://opendata-nzta.opendata.arcgis.com/datasets/8d684f1841fa4dbea6afaefc8a1ba0fc_0/explore
- Figure.NZ. (n.d.). People who speak Māori, by region, 2018 Census. https://figure.nz/chart/3OjxZbBpv5fOwovb
- Plotly Technologies Inc. (n.d.). Plotly Python open source graphing library. https://plotly.com/python/

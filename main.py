import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import plotly.express as px

DATA_FILE = "data/Crash_Analysis_System_(CAS)_data.csv"
POPULATION_DATA = "data/Census_Population_by_age_by_Regional_Council_2001_2006_2013.csv"
CONDITION = "fine"

# feature 1  Validate user input: Crash Severity Report
def read_int(prompt):
    """ 
    Prompts the user for a valid int and repeats until valid input is given.
    """
    while True:
        num = input(prompt)
        if num.isdigit():
            return int(num)
        else:
            print("Please enter an integer.")

def validate_num(num_list, prompt): 
    '''
    Prompt user for input and return it if it's in num_list.
    '''
    while True:
        num = read_int(prompt)
        if num == 0:
            return 0
        if num in num_list:
            return num
        else:
            print(f"Input Error, Please enter between {min(num_list)} and {max(num_list)}.")


def read_csv_data(filename: str, columns: list[str]) -> list[tuple]:
    """
    IMPORTANT NOTE:
      When completing Part one and Part Two of the project you do NOT need to understand how this function works.
    Reads in data from a list of csv files.
    Returns columns of data requested, in the order given in
    """
    df = pd.read_csv(filename)
    desired_columns = df[columns].fillna('null')  
    return list(desired_columns.itertuples(index=False, name=None))


def menu_select(options: list[str]) -> int:
    """
    - Prints a list of enumerated options and collects the users
    - The user is prompted until they enter a valid menu index
    - returns valid user selection
    """
    prompt = f"0-{len(options) - 1}:: "
    i = 0
    while i < len(options):
        print(f'[{i}] {options[i]}')
        i += 1
    selection = read_int(prompt) # validation user selection 

    while selection < 0 or selection >= len(options):
        print(f'{selection} is not a valid option\nTry again')
        selection = read_int(prompt) 
    return selection


def unique_values(table: list, col_index: int) -> list:  
    """Given a list of tuple returns a sorted list of unique values of a given row.
    Example:
    animals = [
        ("cat", "dog"),   
        ("bird", "dog"),
        ("fish", "fish")
    ]

    print(unique_values(animals, 0)) 
    ['bird', 'cat', 'fish']

    print(unique_values(animals, 1))
    ['dog', 'fish']    
    """
    out = []      
    for row in table:
        if row[col_index] not in out:
            out.append(row[col_index])
    if "null" in out:       
        out.remove('null') 
    out.sort()
    return out

def print_crash_severity_report(year_of_interest: int, speed_of_interest: int, data) -> None:  
    """Prints a table outlining the number of crashes in a given year for a given speed limit"""
    severity_types = unique_values(data, 2)   
    if year_of_interest != 0:  
        crashYear_types = unique_values(data, 0) # feature 3  
        if year_of_interest not in crashYear_types: #feature 3  
            print(f"The year requested does not exist.These records do exist {crashYear_types}")
            return
    
    speedLimit_types = unique_values(data,1)
    if speed_of_interest not in speedLimit_types: #feature 3
        print(f"The speed limit requested does not exist. These records do exist {speedLimit_types}")
        return 
    
    print("Crash Severity by Classification")
    print(f"Speed: {speed_of_interest}")
    if year_of_interest != 0: 
        print(f"Year: {year_of_interest}")
    print()
    for severity_type in severity_types:
        count = 0
        for year, speed_limit, crash_type, temporary_speed_limit in data: # feature 2
            if temporary_speed_limit != None: # Feature 2: Use temporary speed limit if defined instead of normal seed limit
                speed_limit = temporary_speed_limit 
            if year_of_interest == 0:  # feature 4
                if speed_limit == speed_of_interest and crash_type == severity_type:
                    count += 1
            else:   
                if year == year_of_interest and speed_limit == speed_of_interest and crash_type == severity_type:
                    count += 1 
        print(f"{severity_type}: {count}")

def validate_range(range_list):
    '''
    Ask the user to enter a valid start and end num.
    Keeps prompting until start_num < end_num.
    '''
    while True:
        start_num = read_int("pls enter the start year: ")
        end_num = read_int("pls enter the end year: ")
        if start_num in range_list and end_num in range_list:
            if start_num < end_num:
                return start_num, end_num
            else:
                print("Incorrect order of magnitude.")
        else:
            print(f"Input Error, Please enter between {min(range_list)} and {max(range_list)}.")

def crash_reports_over_time_graph(start_year, end_year, data):
    '''
    Display a line graph showing crash reports over time 
    for a selected crash severity type
    '''
    crash_types = unique_values(data, 1)
    index = menu_select(crash_types)
    severity_type = crash_types[index]
    xs = range(start_year,end_year + 1,1)
    ys = []
    for year in xs:
        count = 0
        for crash_year, crash_type in data:
            if year == crash_year and severity_type == crash_type:
                count +=1
        ys.append(count)
    # feature 5 
    axes = plt.axes()
    axes.plot(xs, ys, color="orange", marker="^", linestyle="-")
    x_ticks = np.arange(start_year,end_year + 1,1)
    axes.set_xticks(x_ticks) 
    axes.set_xticklabels([f'{x}' for x in x_ticks]) 
    axes.set_title(f"Crash Reports Over Time Graph From {start_year} to {end_year} ({severity_type})")
    axes.set_xlabel(f"{start_year} to {end_year}")
    axes.set_ylabel("Number of Crashes")
    plt.show()

def cleanse_data(df):
    """
    Convert invalid values ​to nan and then remove all invalid data
    """
    df.replace(['None', '', 'null', 'NULL', 'Null', np.inf, -np.inf], np.nan, inplace=True) #Positive and negative infinity,and divided by 0
    df.dropna(inplace=True) #Only Keep the rows with no missing values remain.
    return df

def a3graph_organise(crash_data, population_data):
    """
    Organises and merges crash and population data for visualisation.
    """
    # This filters the population_data DataFrame to only include rows where the "Age group" column is equal to "Total poeple"，this dataset includes different age groups population
    population_data = population_data[population_data["Age group"] == "Total people"]
    
    # groupby "crashYear", "region", "crashSeverity", and then counts how many crashes occurred in each group
    crash_grouped = crash_data.groupby(["crashYear", "region", "crashSeverity"])["crashSeverity"].count().reset_index(name="Total Severity")
    population_grouped = population_data.groupby(["Region Code", "Census Year"])["Value"].sum().reset_index(name="Total Population")

    # groupby the population dataset by region and census year, then sums the population values by region and census year.
    population_grouped = population_data.groupby(["Region Code", "Census Year"])["Value"].sum().reset_index(name="Total Population")

    # renames columns in you population_grouped DataFrame to merge with crash data 
    population_grouped.rename(columns={"Region Code": "region", "Census Year": "crashYear"}, inplace=True)

    #left join between two pandas DataFrames: crash_grouped and population_grouped, matching on the columns "crashYear" and "region"
    merged_data = pd.merge(crash_grouped, population_grouped, on=["crashYear", "region"], how="left")

    #adds a new column to the merged_left DataFrame, called Severity per 1000 People, which shows the number of crashes per 1000 people for each region and year.
    merged_data["Severity per 1000 People"] = (merged_data["Total Severity"] / merged_data["Total Population"]) * 1000

    # clean the data 
    merged_all = cleanse_data(merged_data)
    return merged_all

def a3graph(data):
    """
    generated an interactive stacked bar chart to display the distribution of crash severity by year and region 
    """
    fig = px.bar(
        data,
        x="region",
        y="Severity per 1000 People",
        color="crashSeverity",
        animation_frame="crashYear",
        title="Regional Distribution of Crash Severity Rates per 1000 People",
        labels={"Proportion": "Proportion of Total Crashes", "region": "Region", "crashSeverity": "Crash Severity"},
        height=600
    )
    fig.show()

def main():
    """Small application that presents tables and graphs based on crash data"""
    menu_options = [
        "Crash Severity Report",
        "Crash Reports Over Time Graph",
        "Regional Distribution of Crash Severity Rates per 1000 People",
        "Bye"
    ]
    option = menu_select(menu_options)
    if option == 0:
        data = read_csv_data(DATA_FILE, ["crashYear", "speedLimit", "crashSeverity", "temporarySpeedLimit"]) #feature 2: add "temporarySpeedLimit" variable
        crashYear_list = unique_values(data, 0)   
        speedLimit_list = unique_values(data, 1) 
        year = validate_num(crashYear_list, "Pls put Year (sigle year crash report) or 0 (a crash report across all years records): ")
        speed_limit = validate_num(speedLimit_list, "Speed Limit: ")
        print_crash_severity_report(year, speed_limit, data)  

    elif option == 1:
        data = read_csv_data(DATA_FILE, ["crashYear", "crashSeverity"])
        crashYear_list = unique_values(data, 0)
        start_year, end_year = validate_range(crashYear_list)
        crash_reports_over_time_graph(start_year, end_year, data)

    elif option == 2:
        crash_data = pd.read_csv(DATA_FILE, usecols = ["crashYear", "crashSeverity", "region"])
        population_data = pd.read_csv(POPULATION_DATA, usecols = ["Region Code", "Census Year", "Value", "Age group"])
        merged_all = a3graph_organise(crash_data, population_data) 
        a3graph(merged_all) #regional distribution of crash severity rates per 1000 people
    elif option ==3:
       print("Bye")
main()    
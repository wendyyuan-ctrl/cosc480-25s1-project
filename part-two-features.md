# Part Two Features
Below are a list of features that are to be completed for the second part of the assignment. Refer to the Project section of the course page for more detail on each feature.

Please fill in the section for each feature, replace all text below each heading.

## 1. Validate user input: Crash Severity Report
How I Implemented This Feature:

To make sure users enter valid input when using the Crash Severity Report feature, I added two functions: read_int() and validate_num().

The read_int() function keeps asking the user for input until they enter a valid integer. It checks if the input is a number using .isdigit(). If it is, it converts the input to an integer and returns it. If not, it shows an error message and asks again—this process repeats in a loop until the user enters something valid.

Building on that, the validate_num() function takes a list of valid numbers and checks whether the user’s input is one of them. It uses read_int() to get a number first, then checks if it’s in the list. If the user enters 0, the function treats it as an exit signal and returns right away. If the number isn’t in the list, an error message is shown and the user is prompted again. This continues until a valid choice is made.

The coding choices you made and why:
Continuous prompting with while True: Both functions use a loop that runs until the user enters something acceptable. This helps prevent the program from crashing or processing bad input.

Validating with .isdigit(): In read_int(), I used .isdigit() to confirm the input is a number. That way, anything like letters or symbols gets rejected right away, and the user is asked to try again.

Flexible list checking: validate_num() checks whether the input exists in a list of valid values. This makes it reusable for different types of data—like years or speed limits—and ensures only meaningful input gets through.

## 2. Use temporary speed limit if defined instead of normal speed limit
How I Implemented This Feature:
Firstly, I modified the data reading process by adding "temporarySpeedLimit" as an additional column when reading the CSV file. This ensures that we can access the temporary speed limits when processing the crash data.

Next, I updated the for loop to include a new variable, temporary_speed_limit, resulting in four variables: year, speed_limit, crash_type, and temporary_speed_limit. Inside the loop, I added an if statement to check whether a temporary speed limit is available. If it is, the temporary value replaces the regular speed_limit. This ensures that crash analysis always uses the most accurate speed limit at the time of the crash, giving priority to temporary limits over permanent ones.

The coding choices you made and why:
Modifying Data Reading: By dynamically including the "temporarySpeedLimit" column from the dataset, the program becomes more flexible.

Loop Update with Conditional Replacement: The logic inside the for loop prioritizes temporary speed limits when they exist. This helps improve the accuracy of the analysis, especially in real-world situations where speed limits can change temporarily due to construction or events.

Use of if Statement: The if condition checks whether temporary_speed_limit is not None.

## 3. Warn the user if no records are found  
How I Implemented This Feature:
Implemented a check inside the print_crash_severity_report() function to determine whether the user-requested year or speed limit exists in the dataset. This is done using the unique_values() function, which generate a deduplicated and sorted list of values from the year and speed limit columns in the dataset. Then, using an if statement to check whether the user’s input (either the selected year or speed limit) exists in these lists.

If the user enters a year that does not exist in the dataset—such as 2025, which is outside the range of the collected data—the function prints a clear message informing the user that the year they requested is not available. It also displays a list of all valid years that are present in the dataset.

Similarly, if the speed limit the user enters doesn’t exist, the program displays an appropriate message and provides the available speed limit values. The function then exits using return to avoid processing invalid input.

This makes it clear to users why their input didn't work and helps guide them to valid, available data.

The coding choices you made and why:
Checking against actual dataset values: The program reads the available values directly from the dataset using unique_values(). This ensures the input validation is always up to date, even if the dataset changes.

User-friendly feedback: When the user enters a year or speed limit that isn’t found in the data, the program doesn’t just say “invalid input”—it tells the user exactly what the valid options are. 

This kind of feedback improves the overall user experience and reduces confusion.

## 4. Add all years: Crash Severity Report
How I Implemented This Feature:
The program uses the variable year receive user input. If the user wants to generate a crash report across all years, they can enter 0, and the program sets year_of_interest = 0. Otherwise, if a specific year is entered, the program converts the input to an integer and validates it using the validate_num function.

Next, the program will call the function print_crash_severity_report(year_of_interest, speed_limit). Inside this function, there is an if statement that checks whether year_of_interest is equal to 0. If it is equal to 0, it means that no year filtering condition has been applied, and the report will cover all data records of all years. Then only the speed limit and severity_type will be filtered. Otherwise, it will filter the data based on the specific year provided. This logic ensures that flexible reporting functions can be achieved whether for a single year or all available years.

The coding choices you made and why:
Using year_of_interest = 0 to represent "All Years":This approach simplifies the condition checks by using 0 as a flag to bypass year filtering， which make the code cleaner, shorter, and easier to maintain.

Validating user input with validate_year(): Ensures that when users enter a specific year, it is within the valid range from the dataset. Thus, prevents errors during filtering and improves the program's robustness.

Using an if condition inside print_crash_severity_report(): Allows the program to distinguish between "all years" and "single year" mode. Thus, the program can ensure accurate and relevant filtering based on user input.

## 5. Implement Crash Reports Over Time Graph
how you implemented this feature:
Created a feature that displays a time series line graph to show how the number of crash reports has changed over a user-defined period. The user is first prompted to enter a start and end year using the validate_range() function. This function ensures both values are within the valid year range (based on data) and that the start year is less than the end year. If not, the user is shown an error message and asked to re-enter values.

Once a valid time range is selected, the user is prompted to choose a crash severity type (e.g., Non-Injury Crash, Minor Crash) using the menu_select() function, which presents all available crash types in a numbered menu format.

The crash_reports_over_time_graph() function then iterates through the crash data and counts the number of incidents for the selected crash type in each year within the chosen range. It uses matplotlib to display this data in a line graph, with clearly labeled axes, a title, and markers to improve readability. The numpy library is used to generate evenly spaced year ticks on the x-axis.

This implementation helps users understand trends in crash data over time, filtered by specific crash types of interest.

The coding choices you made and why:
Validating the year range: The validate_range() function makes sure the user enters a start and end year that actually exist in the dataset, and that the start year is before the end year. This prevents the graph from being empty or not making sense.

Prompting user to choose crash type: Instead of hardcoding options, the program uses menu_select() to show crash types directly from the data. That way, users can easily pick the type they’re interested in—like “Minor Crash” or “Non-Injury Crash.”

Input validation and feedback: If the user enters a year that’s out of range, or selects an invalid crash type, the program gives a error message explaining what went wrong and what values are acceptable. This helps make the program easy to use.

Looping through data to count crashes: The program uses simple loops to go through the data and count how many crashes happened each year for the selected crash type. 

Using matplotlib for visualization: The crash trends are shown using matplotlib.pyplot. The graph has labels, colored lines with triangle markers, and customized year ticks using NumPy. It’s clear and easy to read.

Designed to be flexible: Since the years and crash types are pulled directly from the dataset, the program automatically adapts if the data changes or gets updated. You don’t have to change the code, it works.

